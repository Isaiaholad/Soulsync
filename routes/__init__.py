"""
SoulSync Arena - Route Blueprints
"""

from .main import bp as main_bp
from .game import bp as game_bp
from .profile import bp as profile_bp
from .leaderboard import bp as leaderboard_bp

__all__ = ['main_bp', 'game_bp', 'profile_bp', 'leaderboard_bp']
