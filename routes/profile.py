"""
Profile Routes - User profiles and statistics
"""
from flask import Blueprint, render_template, session, redirect, url_for, request, jsonify
from models.user import db, User
from models.match import Match
from models.achievement import UserAchievement, Achievement
from game_engine.gamification import GamificationEngine
from sqlalchemy import desc

bp = Blueprint('profile', __name__)


@bp.route('/')
@bp.route('/<username>')
def view_profile(username=None):
    """View user profile"""
    if not username:
        # View own profile
        if 'user_id' not in session:
            return redirect(url_for('main.start'))
        user = User.query.get(session['user_id'])
    else:
        user = User.query.filter_by(username=username).first_or_404()

    # Get user statistics
    level, current_xp, xp_for_next = GamificationEngine.calculate_level_from_xp(user.total_xp)
    rank_title = GamificationEngine.get_rank_title(level)

    # Get recent matches
    recent_matches = Match.query.filter(
        (Match.player1_id == user.id) | (Match.player2_id == user.id)
    ).order_by(desc(Match.created_at)).limit(10).all()

    # Get achievements
    user_achievements = UserAchievement.query.filter_by(
        user_id=user.id
    ).join(Achievement).all()

    # Calculate progress percentage
    progress_percent = (current_xp / xp_for_next * 100) if xp_for_next > 0 else 0

    stats = {
        'level': level,
        'current_xp': current_xp,
        'xp_for_next': xp_for_next,
        'progress_percent': round(progress_percent, 1),
        'rank_title': rank_title,
        'total_matches': user.total_matches,
        'current_streak': user.current_streak,
        'longest_streak': user.longest_streak,
        'average_compatibility': round(user.average_compatibility, 1),
        'perfect_matches': user.perfect_matches,
        'mystery_matches': user.mystery_matches,
        'total_reveals': user.total_reveals
    }

    return render_template(
        'profile/view.html',
        user=user,
        stats=stats,
        recent_matches=recent_matches,
        achievements=user_achievements
    )


@bp.route('/edit', methods=['GET', 'POST'])
def edit_profile():
    """Edit user profile"""
    if 'user_id' not in session:
        return redirect(url_for('main.start'))

    user = User.query.get(session['user_id'])

    if request.method == 'POST':
        data = request.get_json()

        # Update allowed fields
        if 'display_name' in data:
            user.display_name = data['display_name']
        if 'bio' in data:
            user.bio = data['bio']
        if 'age_range' in data:
            user.age_range = data['age_range']

        db.session.commit()

        return jsonify({'success': True, 'user': user.to_dict()})

    return render_template('profile/edit.html', user=user)


@bp.route('/achievements')
def achievements():
    """View all achievements and progress"""
    if 'user_id' not in session:
        return redirect(url_for('main.start'))

    user = User.query.get(session['user_id'])

    # Get all achievements
    all_achievements = Achievement.query.all()

    # Get user's earned achievements
    earned_ids = [ua.achievement_id for ua in UserAchievement.query.filter_by(user_id=user.id).all()]

    # Separate earned and locked
    earned = [a for a in all_achievements if a.id in earned_ids]
    locked = [a for a in all_achievements if a.id not in earned_ids]

    return render_template(
        'profile/achievements.html',
        user=user,
        earned=earned,
        locked=locked
    )


@bp.route('/stats')
def stats():
    """Detailed statistics"""
    if 'user_id' not in session:
        return redirect(url_for('main.start'))

    user = User.query.get(session['user_id'])

    # Get match type breakdown
    match_breakdown = {
        'romance': user.romance_matches,
        'friendship': user.friendship_matches,
        'mystery': user.mystery_matches
    }

    # Get compatibility distribution
    matches = Match.query.filter(
        (Match.player1_id == user.id) | (Match.player2_id == user.id),
        Match.status == 'completed'
    ).all()

    score_ranges = {
        '0-30': 0,
        '31-50': 0,
        '51-70': 0,
        '71-85': 0,
        '86-95': 0,
        '96-100': 0
    }

    for match in matches:
        score = match.overall_score
        if score <= 30:
            score_ranges['0-30'] += 1
        elif score <= 50:
            score_ranges['31-50'] += 1
        elif score <= 70:
            score_ranges['51-70'] += 1
        elif score <= 85:
            score_ranges['71-85'] += 1
        elif score <= 95:
            score_ranges['86-95'] += 1
        else:
            score_ranges['96-100'] += 1

    return render_template(
        'profile/stats.html',
        user=user,
        match_breakdown=match_breakdown,
        score_ranges=score_ranges
    )


@bp.route('/badges')
def badges():
    """View badge progress"""
    if 'user_id' not in session:
        return redirect(url_for('main.start'))

    user = User.query.get(session['user_id'])

    # Calculate badge progress
    badge_progress = []

    # Lover badge
    lover_badge = GamificationEngine.update_badge_progress('lover', user.romance_matches)
    if lover_badge:
        badge_progress.append(lover_badge)

    # Friend badge
    friend_badge = GamificationEngine.update_badge_progress('friend', user.friendship_matches)
    if friend_badge:
        badge_progress.append(friend_badge)

    # Streak badge
    streak_badge = GamificationEngine.update_badge_progress('streak', user.longest_streak)
    if streak_badge:
        badge_progress.append(streak_badge)

    return render_template(
        'profile/badges.html',
        user=user,
        badge_progress=badge_progress
    )
