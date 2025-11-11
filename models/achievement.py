"""
Achievement Models
"""
from datetime import datetime
from models.user import db


class Achievement(db.Model):
    """Achievement definitions"""

    __tablename__ = 'achievements'

    id = db.Column(db.Integer, primary_key=True)
    achievement_id = db.Column(db.String(50), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    icon = db.Column(db.String(10), nullable=False)
    xp_reward = db.Column(db.Integer, default=0)
    category = db.Column(db.String(20), default='general')
    rarity = db.Column(db.String(20), default='common')  # common, rare, epic, legendary

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Achievement {self.name}>'

    def to_dict(self):
        return {
            'id': self.id,
            'achievement_id': self.achievement_id,
            'name': self.name,
            'description': self.description,
            'icon': self.icon,
            'xp_reward': self.xp_reward,
            'category': self.category,
            'rarity': self.rarity
        }


class UserAchievement(db.Model):
    """User's earned achievements"""

    __tablename__ = 'user_achievements'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    achievement_id = db.Column(db.Integer, db.ForeignKey('achievements.id'), nullable=False)

    earned_at = db.Column(db.DateTime, default=datetime.utcnow)
    progress = db.Column(db.Integer, default=100)  # Percentage completion

    # Relationship
    achievement = db.relationship('Achievement', backref='user_achievements')

    def __repr__(self):
        return f'<UserAchievement user={self.user_id} achievement={self.achievement_id}>'

    def to_dict(self):
        return {
            'user_id': self.user_id,
            'achievement': self.achievement.to_dict() if self.achievement else None,
            'earned_at': self.earned_at.isoformat() if self.earned_at else None,
            'progress': self.progress
        }


class Badge(db.Model):
    """Badge definitions"""

    __tablename__ = 'badges'

    id = db.Column(db.Integer, primary_key=True)
    badge_id = db.Column(db.String(50), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    icon = db.Column(db.String(10), nullable=False)
    category = db.Column(db.String(20), nullable=False)
    max_level = db.Column(db.Integer, default=4)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Badge {self.name}>'


class UserBadge(db.Model):
    """User's earned badges with levels"""

    __tablename__ = 'user_badges'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    badge_id = db.Column(db.Integer, db.ForeignKey('badges.id'), nullable=False)

    current_level = db.Column(db.Integer, default=1)
    progress = db.Column(db.Integer, default=0)

    earned_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    badge = db.relationship('Badge', backref='user_badges')
    user = db.relationship('User', backref='badges')

    def __repr__(self):
        return f'<UserBadge user={self.user_id} badge={self.badge_id} level={self.current_level}>'

    def to_dict(self):
        return {
            'badge': self.badge.to_dict() if self.badge else None,
            'current_level': self.current_level,
            'progress': self.progress,
            'earned_at': self.earned_at.isoformat() if self.earned_at else None
        }
