"""
Match Model
"""
from datetime import datetime
from models.user import db


class Match(db.Model):
    """Match/Game session model"""

    __tablename__ = 'matches'

    id = db.Column(db.Integer, primary_key=True)
    match_id = db.Column(db.String(50), unique=True, nullable=False, index=True)

    # Players
    player1_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    player2_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    player1_name = db.Column(db.String(100), nullable=False)  # For anonymous matches
    player2_name = db.Column(db.String(100), nullable=True)

    # Match Type
    match_type = db.Column(db.String(20), default='general')  # romance, friendship, mystery, quick
    is_mystery = db.Column(db.Boolean, default=False)

    # Mystery Mode
    player1_mask = db.Column(db.String(20), nullable=True)
    player2_mask = db.Column(db.String(20), nullable=True)
    identity_revealed = db.Column(db.Boolean, default=False)
    reveal_timestamp = db.Column(db.DateTime, nullable=True)

    # FLAMES Results
    flames_result = db.Column(db.String(20), nullable=True)
    flames_emoji = db.Column(db.String(10), nullable=True)

    # Quiz Data
    quiz_length = db.Column(db.Integer, default=10)
    questions_data = db.Column(db.JSON, nullable=True)  # Store questions
    player1_answers = db.Column(db.JSON, nullable=True)
    player2_answers = db.Column(db.JSON, nullable=True)

    # Compatibility Scores
    overall_score = db.Column(db.Float, default=0.0)
    personality_score = db.Column(db.Float, default=0.0)
    energy_score = db.Column(db.Float, default=0.0)
    communication_score = db.Column(db.Float, default=0.0)
    values_score = db.Column(db.Float, default=0.0)
    vibe_score = db.Column(db.Float, default=0.0)

    # Match Statistics
    matching_answers = db.Column(db.Integer, default=0)
    completion_time = db.Column(db.Integer, nullable=True)  # seconds
    xp_awarded = db.Column(db.Integer, default=0)

    # Status
    status = db.Column(db.String(20), default='pending')  # pending, active, completed, abandoned
    completed_at = db.Column(db.DateTime, nullable=True)

    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<Match {self.match_id}>'

    def to_dict(self):
        """Convert match to dictionary"""
        return {
            'id': self.id,
            'match_id': self.match_id,
            'match_type': self.match_type,
            'is_mystery': self.is_mystery,
            'player1_name': self.player1_name,
            'player2_name': self.player2_name,
            'player1_mask': self.player1_mask if self.is_mystery else None,
            'player2_mask': self.player2_mask if self.is_mystery else None,
            'identity_revealed': self.identity_revealed,
            'flames_result': self.flames_result,
            'flames_emoji': self.flames_emoji,
            'overall_score': round(self.overall_score, 1),
            'matching_answers': self.matching_answers,
            'quiz_length': self.quiz_length,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'completed_at': self.completed_at.isoformat() if self.completed_at else None
        }

    def get_result_summary(self):
        """Get formatted match result summary"""
        return {
            'players': f"{self.player1_name} & {self.player2_name}",
            'flames': {
                'result': self.flames_result,
                'emoji': self.flames_emoji
            },
            'compatibility': {
                'overall': round(self.overall_score, 1),
                'breakdown': {
                    'personality': round(self.personality_score, 1),
                    'energy': round(self.energy_score, 1),
                    'communication': round(self.communication_score, 1),
                    'values': round(self.values_score, 1),
                    'vibe': round(self.vibe_score, 1)
                }
            },
            'stats': {
                'matching_answers': self.matching_answers,
                'total_questions': self.quiz_length,
                'match_rate': round((self.matching_answers / self.quiz_length * 100), 1) if self.quiz_length else 0
            }
        }

    def can_reveal_identity(self, min_score=65, min_matches=5):
        """Check if mystery identity can be revealed"""
        if not self.is_mystery:
            return False, "Not a mystery match"

        if self.identity_revealed:
            return False, "Already revealed"

        if self.overall_score < min_score:
            return False, f"Need {min_score - self.overall_score:.0f}% more compatibility"

        if self.matching_answers < min_matches:
            return False, f"Need {min_matches - self.matching_answers} more matches"

        return True, "Ready to reveal!"

    def reveal_identities(self):
        """Reveal mystery identities"""
        if self.is_mystery and not self.identity_revealed:
            self.identity_revealed = True
            self.reveal_timestamp = datetime.utcnow()
            return True
        return False

    def complete_match(self, xp_awarded=0):
        """Mark match as completed"""
        self.status = 'completed'
        self.completed_at = datetime.utcnow()
        self.xp_awarded = xp_awarded
        self.updated_at = datetime.utcnow()
