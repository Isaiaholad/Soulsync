"""
SoulSync Arena - Configuration
"""
import os
from datetime import timedelta

class Config:
    """Base configuration"""

    # Flask
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'

    # Database
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///soulsync.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Session
    SESSION_TYPE = 'filesystem'
    SESSION_PERMANENT = True
    PERMANENT_SESSION_LIFETIME = timedelta(days=7)
    SESSION_FILE_DIR = os.path.join(os.path.dirname(__file__), 'flask_session')

    # SocketIO
    SOCKETIO_ASYNC_MODE = 'threading'

    # Game Settings
    MIN_COMPATIBILITY_FOR_REVEAL = 65
    MATCHES_NEEDED_FOR_REVEAL = 5
    XP_PER_MATCH = 10
    XP_STREAK_MULTIPLIER = 1.5

    # Quiz Settings
    DEFAULT_QUIZ_LENGTH = 10
    QUICK_QUIZ_LENGTH = 5
    DEEP_QUIZ_LENGTH = 15

    # Mystery Mode
    AVAILABLE_MASKS = ['👻', '🐆', '✨', '🃏', '💘', '🌙', '🔥', '🎭']

    # Achievements
    ACHIEVEMENTS = {
        'first_match': {'name': 'First Connection', 'xp': 50, 'icon': '🌟'},
        'reveal_identity': {'name': 'Unmasked', 'xp': 100, 'icon': '👁️'},
        'perfect_match': {'name': 'Perfect Storm', 'xp': 200, 'icon': '💯'},
        'heartbreaker': {'name': 'Heartbreaker', 'xp': 75, 'icon': '💔'},
        'friend_maker': {'name': 'Friend Maker', 'xp': 150, 'icon': '🤝'},
        'chaos_king': {'name': 'Chaos King', 'xp': 125, 'icon': '😈'},
        'streak_week': {'name': 'Week Warrior', 'xp': 300, 'icon': '🔥'},
        'mystery_master': {'name': 'Mystery Master', 'xp': 250, 'icon': '🕵️'},
    }

    # Badges
    BADGES = {
        'lover': {'levels': [1, 10, 50, 100], 'icon': '💖'},
        'friend': {'levels': [1, 10, 50, 100], 'icon': '🤝'},
        'quiz_master': {'levels': [10, 50, 100, 500], 'icon': '🧠'},
        'streak': {'levels': [3, 7, 30, 100], 'icon': '🔥'},
    }

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False

    # Override with environment variables in production
    SECRET_KEY = os.environ.get('SECRET_KEY')
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
