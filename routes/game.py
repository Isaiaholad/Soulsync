"""
Game Routes - All game modes and match logic
"""
from flask import Blueprint, render_template, session, redirect, url_for, request, jsonify
from models.user import db, User
from models.match import Match
from game_engine import FlamesEngine, CompatibilityEngine, QuizEngine, MysteryEngine, GamificationEngine
from datetime import datetime
import uuid

bp = Blueprint('game', __name__)


@bp.route('/flames', methods=['GET', 'POST'])
def flames():
    """FLAMES game mode"""
    if 'user_id' not in session:
        return redirect(url_for('main.start'))

    if request.method == 'POST':
        data = request.get_json()
        name1 = data.get('name1', '').strip()
        name2 = data.get('name2', '').strip()

        if not name1 or not name2:
            return jsonify({'error': 'Both names required'}), 400

        # Calculate FLAMES
        result = FlamesEngine.analyze_names(name1, name2)

        # Create match record
        match_id = f"flames_{uuid.uuid4().hex[:12]}"
        user = User.query.get(session['user_id'])

        match = Match(
            match_id=match_id,
            player1_id=user.id,
            player1_name=name1,
            player2_name=name2,
            match_type='romance',
            flames_result=result['result'],
            flames_emoji=result['emoji'],
            overall_score=result['compatibility_score'],
            status='completed',
            completed_at=datetime.utcnow()
        )
        db.session.add(match)
        db.session.commit()

        # Store in session for quiz
        session['current_match_id'] = match.id
        session['flames_result'] = result

        return jsonify({
            'success': True,
            'result': result,
            'next_step': url_for('game.quiz', match_id=match.id)
        })

    return render_template('game/flames.html')


@bp.route('/quiz/<int:match_id>', methods=['GET', 'POST'])
def quiz(match_id):
    """Compatibility quiz"""
    if 'user_id' not in session:
        return redirect(url_for('main.start'))

    match = Match.query.get_or_404(match_id)
    user = User.query.get(session['user_id'])

    if request.method == 'POST':
        data = request.get_json()
        player = data.get('player')  # 1 or 2
        answers = data.get('answers', [])

        if player == 1:
            match.player1_answers = answers
        elif player == 2:
            match.player2_answers = answers

        db.session.commit()

        # Check if both completed
        if match.player1_answers and match.player2_answers:
            # Calculate compatibility
            categories = QuizEngine.get_question_categories(match.questions_data)
            compat_result = CompatibilityEngine.calculate_advanced_score(
                match.player1_answers,
                match.player2_answers,
                categories
            )

            # Update match
            match.overall_score = compat_result['overall_score']
            match.matching_answers = compat_result['total_matches']

            # Update category scores
            cats = compat_result['categories']
            match.personality_score = cats.get('personality', {}).get('score', 0)
            match.energy_score = cats.get('energy', {}).get('score', 0)
            match.communication_score = cats.get('communication', {}).get('score', 0)
            match.values_score = cats.get('values', {}).get('score', 0)
            match.vibe_score = cats.get('vibe', {}).get('score', 0)

            # Award XP
            base_xp = GamificationEngine.award_xp('match_completed')
            if match.overall_score >= 95:
                base_xp += GamificationEngine.award_xp('perfect_match')
            elif match.overall_score >= 80:
                base_xp += GamificationEngine.award_xp('high_compatibility')

            # Apply streak multiplier
            multiplier = GamificationEngine.get_streak_multiplier(user.current_streak)
            total_xp = int(base_xp * multiplier)

            # Update user
            leveled_up = user.add_xp(total_xp)
            user.update_stats({
                'questions_answered': len(answers),
                'compatibility_score': match.overall_score,
                'match_type': match.match_type
            })

            match.complete_match(xp_awarded=total_xp)
            db.session.commit()

            # Check achievements
            achievements = GamificationEngine.check_achievements({
                'matches': user.total_matches,
                'perfect_matches': user.perfect_matches,
                'low_matches': user.low_matches,
                'reveals': user.total_reveals,
                'mystery_matches': user.mystery_matches,
                'streak_days': user.current_streak,
                'questions_answered': user.questions_answered
            })

            return jsonify({
                'success': True,
                'compatibility': compat_result,
                'xp_awarded': total_xp,
                'leveled_up': leveled_up,
                'new_level': user.level if leveled_up else None,
                'achievements': [a for a in achievements],
                'redirect': url_for('game.result', match_id=match.id)
            })

        return jsonify({'success': True, 'waiting_for': 'player2' if player == 1 else 'player1'})

    # Generate quiz
    if not match.questions_data:
        questions = QuizEngine.get_quiz_by_mode(match.match_type)
        match.questions_data = questions
        match.quiz_length = len(questions)
        db.session.commit()

    return render_template('game/quiz.html', match=match, questions=match.questions_data)


@bp.route('/result/<int:match_id>')
def result(match_id):
    """Show match results"""
    if 'user_id' not in session:
        return redirect(url_for('main.start'))

    match = Match.query.get_or_404(match_id)

    # Get verdict message
    verdict = CompatibilityEngine.generate_verdict(
        match.overall_score,
        match.flames_result
    )

    # Get relationship advice
    category_scores = {
        'personality': {'score': match.personality_score},
        'energy': {'score': match.energy_score},
        'communication': {'score': match.communication_score},
        'values': {'score': match.values_score},
        'vibe': {'score': match.vibe_score}
    }

    advice = CompatibilityEngine.get_relationship_advice(
        match.overall_score,
        category_scores
    )

    # Check mystery reveal eligibility
    can_reveal, reveal_msg, requirements = False, "", []
    if match.is_mystery:
        can_reveal, reveal_msg, requirements = MysteryEngine.check_reveal_eligibility(
            match.overall_score,
            match.matching_answers,
            True  # For demo, assume both agreed
        )

    return render_template(
        'game/result.html',
        match=match,
        verdict=verdict,
        advice=advice,
        can_reveal=can_reveal,
        reveal_msg=reveal_msg,
        requirements=requirements
    )


@bp.route('/mystery', methods=['GET', 'POST'])
def mystery():
    """Mystery mode - anonymous matching"""
    if 'user_id' not in session:
        return redirect(url_for('main.start'))

    user = User.query.get(session['user_id'])

    if request.method == 'POST':
        data = request.get_json()
        action = data.get('action')

        if action == 'assign_mask':
            # Assign random mask
            mask = MysteryEngine.assign_random_mask()
            user.current_mask = mask['id']
            db.session.commit()

            return jsonify({'success': True, 'mask': mask})

        elif action == 'start_match':
            # Create mystery match
            match_id = MysteryEngine.generate_mystery_match_id()
            mask1 = MysteryEngine.get_mask_by_id(user.current_mask or 'ghost')

            match = Match(
                match_id=match_id,
                player1_id=user.id,
                player1_name=user.username,
                player1_mask=mask1['id'],
                match_type='mystery',
                is_mystery=True,
                status='active'
            )
            db.session.add(match)
            db.session.commit()

            return jsonify({
                'success': True,
                'match_id': match.id,
                'redirect': url_for('game.quiz', match_id=match.id)
            })

    return render_template('game/mystery.html', user=user)


@bp.route('/reveal/<int:match_id>', methods=['POST'])
def reveal_identity(match_id):
    """Reveal mystery identities"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401

    match = Match.query.get_or_404(match_id)
    user = User.query.get(session['user_id'])

    if not match.is_mystery:
        return jsonify({'error': 'Not a mystery match'}), 400

    can_reveal, msg, _ = MysteryEngine.check_reveal_eligibility(
        match.overall_score,
        match.matching_answers,
        True
    )

    if not can_reveal:
        return jsonify({'error': msg}), 400

    # Reveal identities
    if match.reveal_identities():
        # Award bonus XP
        bonus_xp = MysteryEngine.calculate_mystery_bonus_xp(
            match.overall_score,
            match.quiz_length,
            5  # Estimated time
        )

        user.add_xp(bonus_xp)
        user.total_reveals += 1
        db.session.commit()

        # Get animation data
        animation = MysteryEngine.get_reveal_animation_data(
            match.player1_mask,
            match.player2_mask or 'ghost'
        )

        return jsonify({
            'success': True,
            'revealed': True,
            'player1_name': match.player1_name,
            'player2_name': match.player2_name,
            'bonus_xp': bonus_xp,
            'animation': animation
        })

    return jsonify({'error': 'Already revealed'}), 400


@bp.route('/quick')
def quick_match():
    """Quick match mode"""
    if 'user_id' not in session:
        return redirect(url_for('main.start'))

    return render_template('game/quick.html')
