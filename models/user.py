"""
User Model
"""
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class User(db.Model):
    """User model for SoulSync Arena"""

    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=True)
    display_name = db.Column(db.String(100), nullable=True)

    # Profile
    bio = db.Column(db.Text, nullable=True)
    avatar_url = db.Column(db.String(200), nullable=True)
    age_range = db.Column(db.String(20), nullable=True)

    # Gamification
    total_xp = db.Column(db.Integer, default=0)
    level = db.Column(db.Integer, default=1)
    current_streak = db.Column(db.Integer, default=0)
    longest_streak = db.Column(db.Integer, default=0)

    # Statistics
    total_matches = db.Column(db.Integer, default=0)
    total_reveals = db.Column(db.Integer, default=0)
    questions_answered = db.Column(db.Integer, default=0)
    average_compatibility = db.Column(db.Float, default=0.0)

    # Counts for different match types
    romance_matches = db.Column(db.Integer, default=0)
    friendship_matches = db.Column(db.Integer, default=0)
    mystery_matches = db.Column(db.Integer, default=0)
    perfect_matches = db.Column(db.Integer, default=0)  # 95%+
    low_matches = db.Column(db.Integer, default=0)      # <30%

    # Mystery Mode
    current_mask = db.Column(db.String(20), nullable=True)

    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_match_date = db.Column(db.DateTime, nullable=True)
    last_login = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    matches_as_player1 = db.relationship(
        'Match',
        foreign_keys='Match.player1_id',
        backref='player1',
        lazy='dynamic'
    )
    matches_as_player2 = db.relationship(
        'Match',
        foreign_keys='Match.player2_id',
        backref='player2',
        lazy='dynamic'
    )
    achievements = db.relationship(
        'UserAchievement',
        backref='user',
        lazy='dynamic'
    )

    def __repr__(self):
        return f'<User {self.username}>'

    def to_dict(self):
        """Convert user to dictionary"""
        return {
            'id': self.id,
            'username': self.username,
            'display_name': self.display_name or self.username,
            'level': self.level,
            'total_xp': self.total_xp,
            'current_streak': self.current_streak,
            'total_matches': self.total_matches,
            'average_compatibility': round(self.average_compatibility, 1),
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

    def update_stats(self, match_data: dict):
        """Update user statistics after a match"""
        self.total_matches += 1
        self.questions_answered += match_data.get('questions_answered', 0)

        # Update average compatibility
        if self.average_compatibility == 0:
            self.average_compatibility = match_data.get('compatibility_score', 0)
        else:
            total_score = self.average_compatibility * (self.total_matches - 1)
            total_score += match_data.get('compatibility_score', 0)
            self.average_compatibility = total_score / self.total_matches

        # Update match type counts
        match_type = match_data.get('match_type', 'general')
        if match_type == 'romance':
            self.romance_matches += 1
        elif match_type == 'friendship':
            self.friendship_matches += 1
        elif match_type == 'mystery':
            self.mystery_matches += 1

        # Track perfect/low matches
        score = match_data.get('compatibility_score', 0)
        if score >= 95:
            self.perfect_matches += 1
        elif score < 30:
            self.low_matches += 1

        # Update last match date
        self.last_match_date = datetime.utcnow()
        self.updated_at = datetime.utcnow()

    def add_xp(self, amount: int):
        """Add XP and update level"""
        from game_engine.gamification import GamificationEngine

        self.total_xp += amount
        new_level, _, _ = GamificationEngine.calculate_level_from_xp(self.total_xp)

        if new_level > self.level:
            self.level = new_level
            return True  # Leveled up
        return False

    def update_streak(self):
        """Update login streak"""
        from datetime import date

        today = date.today()

        if not self.last_match_date:
            self.current_streak = 1
        else:
            last_date = self.last_match_date.date()
            days_diff = (today - last_date).days

            if days_diff == 0:
                # Same day, no change
                pass
            elif days_diff == 1:
                # Consecutive day
                self.current_streak += 1
                if self.current_streak > self.longest_streak:
                    self.longest_streak = self.current_streak
            else:
                # Streak broken
                self.current_streak = 1

        self.last_login = datetime.utcnow()
