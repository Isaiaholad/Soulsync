"""
Mystery Identity Engine
Manage anonymous matching and identity reveal mechanics
"""
import random
from typing import Dict, Optional, Tuple
from datetime import datetime


class MysteryEngine:
    """Handle mystery mode matching and identity reveals"""

    # Available masks/identities
    MASKS = [
        {'id': 'ghost', 'emoji': '👻', 'name': 'Ghost', 'vibe': 'mysterious'},
        {'id': 'panther', 'emoji': '🐆', 'name': 'Panther', 'vibe': 'fierce'},
        {'id': 'star', 'emoji': '✨', 'name': 'Star', 'vibe': 'bright'},
        {'id': 'joker', 'emoji': '🃏', 'name': 'Joker', 'vibe': 'chaotic'},
        {'id': 'lover', 'emoji': '💘', 'name': 'Lover', 'vibe': 'romantic'},
        {'id': 'moon', 'emoji': '🌙', 'name': 'Moon', 'vibe': 'calm'},
        {'id': 'fire', 'emoji': '🔥', 'name': 'Fire', 'vibe': 'energetic'},
        {'id': 'mask', 'emoji': '🎭', 'name': 'Phantom', 'vibe': 'theatrical'},
    ]

    # Clue types that can be revealed progressively
    CLUE_TYPES = [
        'age_range',
        'location_hint',
        'hobby',
        'favorite_color',
        'music_genre',
        'personality_trait'
    ]

    @classmethod
    def assign_random_mask(cls) -> Dict:
        """
        Assign a random mystery mask to a user.

        Returns:
            Mask dictionary
        """
        return random.choice(cls.MASKS)

    @classmethod
    def get_mask_by_id(cls, mask_id: str) -> Optional[Dict]:
        """
        Get mask details by ID.

        Args:
            mask_id: Mask identifier

        Returns:
            Mask dictionary or None
        """
        for mask in cls.MASKS:
            if mask['id'] == mask_id:
                return mask
        return None

    @staticmethod
    def check_reveal_eligibility(
        compatibility_score: float,
        matching_answers: int,
        both_agreed: bool,
        min_score: float = 65,
        min_matches: int = 5
    ) -> Tuple[bool, str, List[str]]:
        """
        Check if identity reveal is allowed.

        Args:
            compatibility_score: Current compatibility percentage
            matching_answers: Number of matching quiz answers
            both_agreed: Whether both users clicked reveal
            min_score: Minimum score threshold
            min_matches: Minimum matches threshold

        Returns:
            Tuple of (eligible, status_message, requirements_met)
        """
        requirements_met = []
        requirements_pending = []

        # Check compatibility score
        if compatibility_score >= min_score:
            requirements_met.append(f'✅ Compatibility: {compatibility_score}% (need {min_score}%)')
        else:
            needed = min_score - compatibility_score
            requirements_pending.append(f'❌ Need {needed:.0f}% more compatibility')

        # Check matching answers
        if matching_answers >= min_matches:
            requirements_met.append(f'✅ Matches: {matching_answers}/{min_matches}')
        else:
            needed = min_matches - matching_answers
            requirements_pending.append(f'❌ Need {needed} more matching answers')

        # Check mutual agreement
        if both_agreed:
            requirements_met.append('✅ Both players ready to reveal')
        else:
            requirements_pending.append('❌ Waiting for both players to agree')

        # Determine eligibility
        eligible = (
            compatibility_score >= min_score and
            matching_answers >= min_matches and
            both_agreed
        )

        if eligible:
            status = "🎉 Identity reveal unlocked! The masks come off..."
        else:
            status = "🔒 Keep playing to unlock identity reveal"

        return eligible, status, requirements_met + requirements_pending

    @classmethod
    def generate_progressive_clues(
        cls,
        user_profile: Dict,
        compatibility_score: float
    ) -> List[Dict]:
        """
        Generate progressive clues based on compatibility level.

        Args:
            user_profile: User's profile data
            compatibility_score: Current compatibility score

        Returns:
            List of unlocked clues
        """
        clues = []
        thresholds = [30, 45, 60, 75, 85, 95]

        clue_templates = [
            {'threshold': 30, 'type': 'vague', 'template': 'Somewhere on Earth 🌍'},
            {'threshold': 45, 'type': 'age', 'template': 'Age range: {age_range}'},
            {'threshold': 60, 'type': 'interest', 'template': 'Likes: {interest}'},
            {'threshold': 75, 'type': 'personality', 'template': 'Vibe: {personality}'},
            {'threshold': 85, 'type': 'location', 'template': 'Region: {location}'},
            {'threshold': 95, 'type': 'specific', 'template': 'Favorite: {favorite}'}
        ]

        for clue_template in clue_templates:
            if compatibility_score >= clue_template['threshold']:
                clue = {
                    'unlocked_at': clue_template['threshold'],
                    'type': clue_template['type'],
                    'message': cls._format_clue(clue_template['template'], user_profile)
                }
                clues.append(clue)

        return clues

    @staticmethod
    def _format_clue(template: str, profile: Dict) -> str:
        """Format clue template with profile data."""
        # This would use actual profile data in production
        placeholders = {
            'age_range': '20-25',
            'interest': random.choice(['Music 🎵', 'Gaming 🎮', 'Books 📚', 'Sports ⚽']),
            'personality': random.choice(['Chill', 'Energetic', 'Creative', 'Analytical']),
            'location': random.choice(['West Coast', 'East Coast', 'Midwest', 'International']),
            'favorite': random.choice(['Pizza 🍕', 'Coffee ☕', 'Sunsets 🌅', 'Movies 🎬'])
        }
        return template.format(**placeholders)

    @staticmethod
    def create_emoji_message(text: str, emoji_only_mode: bool = True) -> str:
        """
        Convert text to emoji-only format for mystery chat.

        Args:
            text: Original message
            emoji_only_mode: Whether to enforce emoji-only

        Returns:
            Emoji message (simplified for demo)
        """
        if not emoji_only_mode:
            return text

        # Simple emoji mapping (would be more sophisticated in production)
        emoji_map = {
            'hello': '👋',
            'hi': '👋',
            'love': '❤️',
            'like': '👍',
            'yes': '✅',
            'no': '❌',
            'happy': '😊',
            'sad': '😢',
            'funny': '😂',
            'question': '❓',
            'thinking': '🤔',
        }

        # Convert to lowercase for matching
        lower_text = text.lower()

        # Find matching emojis
        for word, emoji in emoji_map.items():
            if word in lower_text:
                return emoji

        # Default to thinking emoji if no match
        return '🤔'

    @staticmethod
    def generate_mystery_match_id() -> str:
        """
        Generate unique ID for mystery match.

        Returns:
            Unique match ID
        """
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        random_suffix = random.randint(1000, 9999)
        return f"mystery_{timestamp}_{random_suffix}"

    @classmethod
    def get_reveal_animation_data(cls, mask1: str, mask2: str) -> Dict:
        """
        Get data for reveal animation.

        Args:
            mask1: First user's mask ID
            mask2: Second user's mask ID

        Returns:
            Animation configuration
        """
        mask1_data = cls.get_mask_by_id(mask1)
        mask2_data = cls.get_mask_by_id(mask2)

        return {
            'animation_type': 'mask_fall',
            'duration': 2000,  # milliseconds
            'masks': [
                {
                    'emoji': mask1_data['emoji'] if mask1_data else '❓',
                    'position': 'left'
                },
                {
                    'emoji': mask2_data['emoji'] if mask2_data else '❓',
                    'position': 'right'
                }
            ],
            'reveal_sound': 'unlock.mp3',
            'confetti': True
        }

    @staticmethod
    def calculate_mystery_bonus_xp(
        compatibility_score: float,
        questions_answered: int,
        time_to_reveal: int
    ) -> int:
        """
        Calculate bonus XP for completing mystery mode.

        Args:
            compatibility_score: Final compatibility score
            questions_answered: Number of questions before reveal
            time_to_reveal: Time in minutes to reach reveal

        Returns:
            Bonus XP amount
        """
        base_xp = 50

        # Bonus for high compatibility
        if compatibility_score >= 90:
            base_xp += 100
        elif compatibility_score >= 75:
            base_xp += 50

        # Bonus for patience (more questions)
        if questions_answered >= 15:
            base_xp += 75
        elif questions_answered >= 10:
            base_xp += 30

        # Quick reveal bonus
        if time_to_reveal <= 5:
            base_xp += 25

        return base_xp
