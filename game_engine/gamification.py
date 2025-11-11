"""
Gamification Engine
XP, levels, badges, achievements, streaks, and leaderboards
"""
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta
import math


class GamificationEngine:
    """Manage all gamification systems"""

    # XP and Leveling
    BASE_XP_PER_LEVEL = 100
    LEVEL_MULTIPLIER = 1.5

    # XP Rewards
    XP_REWARDS = {
        'match_completed': 10,
        'quiz_completed': 15,
        'high_compatibility': 25,  # Score > 80%
        'perfect_match': 50,  # Score > 95%
        'identity_revealed': 100,
        'streak_day': 20,
        'streak_week': 150,
        'streak_month': 500,
        'first_match': 50,
        'tournament_win': 200,
    }

    # Achievement Definitions
    ACHIEVEMENTS = {
        'first_connection': {
            'id': 'first_connection',
            'name': 'First Connection',
            'description': 'Complete your first match',
            'icon': '🌟',
            'xp': 50,
            'requirement': {'matches': 1}
        },
        'social_butterfly': {
            'id': 'social_butterfly',
            'name': 'Social Butterfly',
            'description': 'Complete 10 matches',
            'icon': '🦋',
            'xp': 100,
            'requirement': {'matches': 10}
        },
        'matchmaker': {
            'id': 'matchmaker',
            'name': 'Matchmaker',
            'description': 'Complete 50 matches',
            'icon': '💘',
            'xp': 250,
            'requirement': {'matches': 50}
        },
        'legend': {
            'id': 'legend',
            'name': 'Legend',
            'description': 'Complete 100 matches',
            'icon': '👑',
            'xp': 500,
            'requirement': {'matches': 100}
        },
        'perfect_storm': {
            'id': 'perfect_storm',
            'name': 'Perfect Storm',
            'description': 'Get 100% compatibility',
            'icon': '💯',
            'xp': 200,
            'requirement': {'perfect_matches': 1}
        },
        'heartbreaker': {
            'id': 'heartbreaker',
            'name': 'Heartbreaker',
            'description': 'Get compatibility below 30%',
            'icon': '💔',
            'xp': 75,
            'requirement': {'low_matches': 1}
        },
        'unmasked': {
            'id': 'unmasked',
            'name': 'Unmasked',
            'description': 'Reveal identity in mystery mode',
            'icon': '👁️',
            'xp': 100,
            'requirement': {'reveals': 1}
        },
        'mystery_master': {
            'id': 'mystery_master',
            'name': 'Mystery Master',
            'description': 'Complete 10 mystery matches',
            'icon': '🕵️',
            'xp': 250,
            'requirement': {'mystery_matches': 10}
        },
        'week_warrior': {
            'id': 'week_warrior',
            'name': 'Week Warrior',
            'description': 'Maintain 7-day streak',
            'icon': '🔥',
            'xp': 300,
            'requirement': {'streak_days': 7}
        },
        'month_legend': {
            'id': 'month_legend',
            'name': 'Month Legend',
            'description': 'Maintain 30-day streak',
            'icon': '🏆',
            'xp': 1000,
            'requirement': {'streak_days': 30}
        },
        'quiz_master': {
            'id': 'quiz_master',
            'name': 'Quiz Master',
            'description': 'Answer 500 quiz questions',
            'icon': '🧠',
            'xp': 400,
            'requirement': {'questions_answered': 500}
        },
        'speed_demon': {
            'id': 'speed_demon',
            'name': 'Speed Demon',
            'description': 'Complete 5 quick matches in one day',
            'icon': '⚡',
            'xp': 150,
            'requirement': {'daily_quick_matches': 5}
        }
    }

    # Badge System
    BADGES = {
        'lover': {
            'name': 'Lover',
            'icon': '💖',
            'levels': [
                {'level': 1, 'requirement': 1, 'name': 'New Romantic'},
                {'level': 2, 'requirement': 10, 'name': 'Love Seeker'},
                {'level': 3, 'requirement': 50, 'name': 'Romance Expert'},
                {'level': 4, 'requirement': 100, 'name': 'Love Legend'}
            ]
        },
        'friend': {
            'name': 'Friend Maker',
            'icon': '🤝',
            'levels': [
                {'level': 1, 'requirement': 1, 'name': 'Friendly'},
                {'level': 2, 'requirement': 10, 'name': 'Social'},
                {'level': 3, 'requirement': 50, 'name': 'Popular'},
                {'level': 4, 'requirement': 100, 'name': 'Everyone\'s Friend'}
            ]
        },
        'chaos': {
            'name': 'Chaos Agent',
            'icon': '😈',
            'levels': [
                {'level': 1, 'requirement': 1, 'name': 'Mischievous'},
                {'level': 2, 'requirement': 10, 'name': 'Chaotic'},
                {'level': 3, 'requirement': 50, 'name': 'Chaos Master'},
                {'level': 4, 'requirement': 100, 'name': 'Chaos King/Queen'}
            ]
        },
        'streak': {
            'name': 'Streak Master',
            'icon': '🔥',
            'levels': [
                {'level': 1, 'requirement': 3, 'name': 'Getting Started'},
                {'level': 2, 'requirement': 7, 'name': 'Week Warrior'},
                {'level': 3, 'requirement': 30, 'name': 'Month Master'},
                {'level': 4, 'requirement': 100, 'name': 'Unstoppable'}
            ]
        }
    }

    @classmethod
    def calculate_level_from_xp(cls, xp: int) -> Tuple[int, int, int]:
        """
        Calculate level and progress from total XP.

        Args:
            xp: Total experience points

        Returns:
            Tuple of (level, xp_for_current_level, xp_needed_for_next)
        """
        level = 1
        xp_required = 0
        xp_remaining = xp

        while xp_remaining >= cls.get_xp_for_level(level + 1):
            xp_required = cls.get_xp_for_level(level + 1)
            xp_remaining -= xp_required
            level += 1

        xp_for_next = cls.get_xp_for_level(level + 1)

        return level, xp_remaining, xp_for_next

    @classmethod
    def get_xp_for_level(cls, level: int) -> int:
        """
        Calculate XP required for a specific level.

        Args:
            level: Target level

        Returns:
            XP required
        """
        if level <= 1:
            return 0
        return int(cls.BASE_XP_PER_LEVEL * math.pow(cls.LEVEL_MULTIPLIER, level - 1))

    @classmethod
    def award_xp(cls, action: str, multiplier: float = 1.0) -> int:
        """
        Award XP for an action.

        Args:
            action: Action identifier
            multiplier: XP multiplier (for streaks, bonuses)

        Returns:
            XP awarded
        """
        base_xp = cls.XP_REWARDS.get(action, 0)
        return int(base_xp * multiplier)

    @classmethod
    def check_achievements(cls, user_stats: Dict) -> List[Dict]:
        """
        Check which achievements user has earned.

        Args:
            user_stats: User's statistics

        Returns:
            List of newly earned achievements
        """
        earned = []

        for achievement_id, achievement in cls.ACHIEVEMENTS.items():
            # Check if already earned
            if achievement_id in user_stats.get('achievements', []):
                continue

            # Check requirements
            requirements = achievement['requirement']
            earned_achievement = True

            for req_key, req_value in requirements.items():
                if user_stats.get(req_key, 0) < req_value:
                    earned_achievement = False
                    break

            if earned_achievement:
                earned.append(achievement)

        return earned

    @classmethod
    def update_badge_progress(cls, badge_type: str, count: int) -> Optional[Dict]:
        """
        Check badge level progress.

        Args:
            badge_type: Type of badge
            count: Current count for badge metric

        Returns:
            Current badge level info or None
        """
        badge = cls.BADGES.get(badge_type)
        if not badge:
            return None

        current_level = None
        for level_info in badge['levels']:
            if count >= level_info['requirement']:
                current_level = level_info
            else:
                break

        if current_level:
            return {
                'badge_type': badge_type,
                'name': badge['name'],
                'icon': badge['icon'],
                'current_level': current_level['level'],
                'level_name': current_level['name'],
                'count': count,
                'requirement': current_level['requirement']
            }

        return None

    @staticmethod
    def calculate_streak(last_match_date: datetime, current_date: datetime = None) -> int:
        """
        Calculate current streak.

        Args:
            last_match_date: Date of last match
            current_date: Current date (defaults to now)

        Returns:
            Current streak count (0 if broken)
        """
        if not current_date:
            current_date = datetime.now()

        # Calculate days difference
        delta = current_date.date() - last_match_date.date()

        # Streak continues if played today or yesterday
        if delta.days <= 1:
            return 1  # Would track actual streak in database
        else:
            return 0  # Streak broken

    @staticmethod
    def get_streak_multiplier(streak_days: int) -> float:
        """
        Get XP multiplier based on streak.

        Args:
            streak_days: Current streak length

        Returns:
            XP multiplier
        """
        if streak_days >= 30:
            return 2.0
        elif streak_days >= 7:
            return 1.5
        elif streak_days >= 3:
            return 1.25
        else:
            return 1.0

    @staticmethod
    def format_leaderboard_entry(
        rank: int,
        username: str,
        score: int,
        level: int,
        badge: Optional[str] = None
    ) -> Dict:
        """
        Format leaderboard entry.

        Args:
            rank: User's rank
            username: Username
            score: Total score/XP
            level: User level
            badge: Optional badge emoji

        Returns:
            Formatted leaderboard entry
        """
        # Medal emojis for top 3
        medal = ''
        if rank == 1:
            medal = '🥇'
        elif rank == 2:
            medal = '🥈'
        elif rank == 3:
            medal = '🥉'

        return {
            'rank': rank,
            'medal': medal,
            'username': username,
            'score': score,
            'level': level,
            'badge': badge or ''
        }

    @classmethod
    def get_rank_title(cls, level: int) -> str:
        """
        Get rank title based on level.

        Args:
            level: User level

        Returns:
            Rank title
        """
        titles = [
            (1, 'Newcomer'),
            (5, 'Seeker'),
            (10, 'Explorer'),
            (20, 'Connector'),
            (30, 'Matchmaker'),
            (40, 'Expert'),
            (50, 'Master'),
            (75, 'Legend'),
            (100, 'Icon')
        ]

        title = 'Newcomer'
        for level_threshold, level_title in titles:
            if level >= level_threshold:
                title = level_title

        return title

    @staticmethod
    def calculate_compatibility_tier_bonus(avg_compatibility: float) -> int:
        """
        Bonus XP based on average compatibility across matches.

        Args:
            avg_compatibility: Average compatibility score

        Returns:
            Bonus XP
        """
        if avg_compatibility >= 90:
            return 500
        elif avg_compatibility >= 80:
            return 250
        elif avg_compatibility >= 70:
            return 100
        elif avg_compatibility >= 60:
            return 50
        else:
            return 0
