"""
Leaderboard Routes - Rankings and competitions
"""
from flask import Blueprint, render_template, request, jsonify
from models.user import User
from models.match import Match
from game_engine.gamification import GamificationEngine
from sqlalchemy import desc, func
from datetime import datetime, timedelta

bp = Blueprint('leaderboard', __name__)


@bp.route('/')
def index():
    """Main leaderboard page"""
    # Get leaderboard type from query param
    lb_type = request.args.get('type', 'xp')

    if lb_type == 'xp':
        leaderboard = get_xp_leaderboard()
        title = 'Top Players by XP'
    elif lb_type == 'matches':
        leaderboard = get_matches_leaderboard()
        title = 'Most Active Players'
    elif lb_type == 'compatibility':
        leaderboard = get_compatibility_leaderboard()
        title = 'Highest Average Compatibility'
    elif lb_type == 'streak':
        leaderboard = get_streak_leaderboard()
        title = 'Longest Streaks'
    else:
        leaderboard = get_xp_leaderboard()
        title = 'Top Players by XP'

    return render_template(
        'leaderboard/index.html',
        leaderboard=leaderboard,
        title=title,
        current_type=lb_type
    )


def get_xp_leaderboard(limit=100):
    """Get top users by total XP"""
    users = User.query.order_by(desc(User.total_xp)).limit(limit).all()

    leaderboard = []
    for rank, user in enumerate(users, 1):
        level, _, _ = GamificationEngine.calculate_level_from_xp(user.total_xp)

        entry = GamificationEngine.format_leaderboard_entry(
            rank=rank,
            username=user.display_name or user.username,
            score=user.total_xp,
            level=level
        )
        leaderboard.append(entry)

    return leaderboard


def get_matches_leaderboard(limit=100):
    """Get top users by match count"""
    users = User.query.order_by(desc(User.total_matches)).limit(limit).all()

    leaderboard = []
    for rank, user in enumerate(users, 1):
        entry = GamificationEngine.format_leaderboard_entry(
            rank=rank,
            username=user.display_name or user.username,
            score=user.total_matches,
            level=user.level,
            badge='🎮'
        )
        leaderboard.append(entry)

    return leaderboard


def get_compatibility_leaderboard(limit=100):
    """Get users with highest average compatibility"""
    users = User.query.filter(
        User.total_matches >= 5  # Minimum 5 matches to qualify
    ).order_by(desc(User.average_compatibility)).limit(limit).all()

    leaderboard = []
    for rank, user in enumerate(users, 1):
        entry = GamificationEngine.format_leaderboard_entry(
            rank=rank,
            username=user.display_name or user.username,
            score=int(user.average_compatibility),
            level=user.level,
            badge='💖'
        )
        leaderboard.append(entry)

    return leaderboard


def get_streak_leaderboard(limit=100):
    """Get users with longest current streaks"""
    users = User.query.order_by(desc(User.current_streak)).limit(limit).all()

    leaderboard = []
    for rank, user in enumerate(users, 1):
        entry = GamificationEngine.format_leaderboard_entry(
            rank=rank,
            username=user.display_name or user.username,
            score=user.current_streak,
            level=user.level,
            badge='🔥'
        )
        leaderboard.append(entry)

    return leaderboard


@bp.route('/weekly')
def weekly():
    """Weekly leaderboard"""
    # Get matches from this week
    week_ago = datetime.utcnow() - timedelta(days=7)

    # Get users with most matches this week
    weekly_stats = db.session.query(
        Match.player1_id,
        func.count(Match.id).label('match_count')
    ).filter(
        Match.created_at >= week_ago,
        Match.status == 'completed'
    ).group_by(Match.player1_id).order_by(desc('match_count')).limit(100).all()

    leaderboard = []
    for rank, (user_id, match_count) in enumerate(weekly_stats, 1):
        user = User.query.get(user_id)
        if user:
            entry = GamificationEngine.format_leaderboard_entry(
                rank=rank,
                username=user.display_name or user.username,
                score=match_count,
                level=user.level,
                badge='📅'
            )
            leaderboard.append(entry)

    return render_template(
        'leaderboard/index.html',
        leaderboard=leaderboard,
        title='Weekly Top Players',
        current_type='weekly'
    )


@bp.route('/api/stats')
def api_stats():
    """API endpoint for global statistics"""
    total_users = User.query.count()
    total_matches = Match.query.filter_by(status='completed').count()
    total_reveals = Match.query.filter_by(identity_revealed=True).count()

    # Average compatibility
    avg_compat = db.session.query(func.avg(Match.overall_score)).filter(
        Match.status == 'completed'
    ).scalar() or 0

    # Most common FLAMES result
    flames_counts = db.session.query(
        Match.flames_result,
        func.count(Match.id)
    ).filter(
        Match.flames_result.isnot(None)
    ).group_by(Match.flames_result).order_by(desc(func.count(Match.id))).first()

    most_common_result = flames_counts[0] if flames_counts else 'N/A'

    return jsonify({
        'total_users': total_users,
        'total_matches': total_matches,
        'total_reveals': total_reveals,
        'average_compatibility': round(avg_compat, 1),
        'most_common_flames': most_common_result
    })
