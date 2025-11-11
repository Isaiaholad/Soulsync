"""
FLAMES Algorithm Engine
Classic name-based compatibility with modern AI-enhanced interpretations
"""
import random
from typing import Dict, Tuple


class FlamesEngine:
    """Enhanced FLAMES compatibility calculator"""

    OUTCOMES = [
        {'code': 'F', 'name': 'Friends', 'emoji': '🤝', 'type': 'friendship'},
        {'code': 'L', 'name': 'Lovers', 'emoji': '💖', 'type': 'romance'},
        {'code': 'A', 'name': 'Affection', 'emoji': '🥰', 'type': 'romance'},
        {'code': 'M', 'name': 'Marriage', 'emoji': '💍', 'type': 'romance'},
        {'code': 'E', 'name': 'Enemies', 'emoji': '😤', 'type': 'rival'},
        {'code': 'S', 'name': 'Soulmates', 'emoji': '💞', 'type': 'romance'}
    ]

    INTERPRETATIONS = {
        'Friends': {
            'message': 'A solid friendship foundation with great potential.',
            'vibe': 'Chill & Supportive',
            'energy': 'Balanced',
            'chaos_level': 'Low'
        },
        'Lovers': {
            'message': 'Strong romantic chemistry detected!',
            'vibe': 'Passionate & Intense',
            'energy': 'High',
            'chaos_level': 'Moderate'
        },
        'Affection': {
            'message': 'Warm feelings and gentle connection.',
            'vibe': 'Soft & Sweet',
            'energy': 'Calm',
            'chaos_level': 'Very Low'
        },
        'Marriage': {
            'message': 'Long-term compatibility is off the charts!',
            'vibe': 'Stable & Committed',
            'energy': 'Steady',
            'chaos_level': 'Low'
        },
        'Enemies': {
            'message': 'Opposites attract... or clash spectacularly!',
            'vibe': 'Chaotic & Unpredictable',
            'energy': 'Explosive',
            'chaos_level': 'Very High'
        },
        'Soulmates': {
            'message': 'This bond has playlist-level chemistry.',
            'vibe': 'Cosmic & Aligned',
            'energy': 'Synchronized',
            'chaos_level': 'Perfectly Balanced'
        }
    }

    CREATIVE_MESSAGES = {
        'Friends': [
            "The type of friends who finish each other's sentences.",
            "Netflix binge-watching companion material.",
            "3 AM conversation energy detected.",
        ],
        'Lovers': [
            "The sparks are flying and we're not talking about WiFi.",
            "Main character energy in a romance novel.",
            "Chemistry teacher would give this an A+.",
        ],
        'Affection': [
            "Soft launch relationship vibes.",
            "The kind of affection that makes others jealous.",
            "Wholesome content only.",
        ],
        'Marriage': [
            "Already planning the wedding playlist.",
            "The 'introduce to parents' level achieved.",
            "Joint bank account compatibility confirmed.",
        ],
        'Enemies': [
            "Rivals to... still rivals? The plot thickens.",
            "The tension is so thick you could cut it with a knife.",
            "Enemies to lovers arc potential: 50/50.",
        ],
        'Soulmates': [
            "The universe literally conspired for this.",
            "Past life connection energy.",
            "They don't make connections like this anymore.",
        ]
    }

    @staticmethod
    def remove_common_letters(name1: str, name2: str) -> int:
        """
        Remove common letters between two names and return count.

        Args:
            name1: First name
            name2: Second name

        Returns:
            Count of remaining letters after removing common ones
        """
        # Convert to lowercase and remove spaces
        n1 = name1.lower().replace(' ', '')
        n2 = name2.lower().replace(' ', '')

        # Remove common letters
        for char in n1[:]:  # Iterate over copy
            if char in n2:
                n2 = n2.replace(char, '', 1)
                n1 = n1.replace(char, '', 1)

        return len(n1 + n2)

    @classmethod
    def calculate(cls, name1: str, name2: str) -> Dict:
        """
        Calculate FLAMES result for two names.

        Args:
            name1: First person's name
            name2: Second person's name

        Returns:
            Dictionary with FLAMES result and interpretations
        """
        if not name1 or not name2:
            raise ValueError("Names cannot be empty")

        # Get letter count
        count = cls.remove_common_letters(name1, name2)

        # Calculate FLAMES outcome
        outcome_index = count % len(cls.OUTCOMES)
        outcome = cls.OUTCOMES[outcome_index]

        # Get interpretation
        interpretation = cls.INTERPRETATIONS[outcome['name']]

        # Get random creative message
        creative_messages = cls.CREATIVE_MESSAGES[outcome['name']]
        creative_message = random.choice(creative_messages)

        return {
            'name1': name1.strip().title(),
            'name2': name2.strip().title(),
            'letter_count': count,
            'result': outcome['name'],
            'emoji': outcome['emoji'],
            'type': outcome['type'],
            'message': interpretation['message'],
            'creative_message': creative_message,
            'vibe': interpretation['vibe'],
            'energy': interpretation['energy'],
            'chaos_level': interpretation['chaos_level']
        }

    @classmethod
    def get_compatibility_score(cls, flames_result: str) -> int:
        """
        Convert FLAMES result to numerical compatibility score.

        Args:
            flames_result: FLAMES outcome name

        Returns:
            Compatibility score (0-100)
        """
        score_map = {
            'Soulmates': random.randint(90, 100),
            'Marriage': random.randint(85, 95),
            'Lovers': random.randint(75, 90),
            'Affection': random.randint(70, 85),
            'Friends': random.randint(60, 80),
            'Enemies': random.randint(30, 60)
        }
        return score_map.get(flames_result, 50)

    @classmethod
    def analyze_names(cls, name1: str, name2: str) -> Dict:
        """
        Full analysis combining FLAMES + compatibility score.

        Args:
            name1: First person's name
            name2: Second person's name

        Returns:
            Complete analysis dictionary
        """
        flames_data = cls.calculate(name1, name2)
        compatibility_score = cls.get_compatibility_score(flames_data['result'])

        return {
            **flames_data,
            'compatibility_score': compatibility_score
        }
