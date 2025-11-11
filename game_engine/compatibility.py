"""
Compatibility Engine
Advanced compatibility scoring based on quiz answers, personality traits, and interactions
"""
from typing import List, Dict, Tuple
import random


class CompatibilityEngine:
    """Calculate compatibility scores from quiz answers and interactions"""

    # Compatibility categories and weights
    CATEGORIES = {
        'personality': {'weight': 0.30, 'icon': '🎭'},
        'energy': {'weight': 0.20, 'icon': '⚡'},
        'communication': {'weight': 0.20, 'icon': '💬'},
        'values': {'weight': 0.15, 'icon': '❤️'},
        'vibe': {'weight': 0.15, 'icon': '✨'}
    }

    # Compatibility levels
    LEVELS = [
        {'min': 0, 'max': 30, 'name': 'Distant', 'emoji': '🌑', 'color': '#666'},
        {'min': 31, 'max': 50, 'name': 'Neutral', 'emoji': '😐', 'color': '#999'},
        {'min': 51, 'max': 65, 'name': 'Friendly', 'emoji': '🙂', 'color': '#4CAF50'},
        {'min': 66, 'max': 80, 'name': 'Connected', 'emoji': '😊', 'color': '#2196F3'},
        {'min': 81, 'max': 90, 'name': 'Strong Match', 'emoji': '🥰', 'color': '#9C27B0'},
        {'min': 91, 'max': 100, 'name': 'Soulmate', 'emoji': '💫', 'color': '#FF1744'}
    ]

    @staticmethod
    def calculate_basic_score(answers1: List[str], answers2: List[str]) -> float:
        """
        Calculate basic compatibility from matching answers.

        Args:
            answers1: First person's quiz answers
            answers2: Second person's quiz answers

        Returns:
            Compatibility percentage (0-100)
        """
        if not answers1 or not answers2:
            return 0.0

        if len(answers1) != len(answers2):
            raise ValueError("Answer lists must be same length")

        matches = sum(1 for a1, a2 in zip(answers1, answers2) if a1 == a2)
        return (matches / len(answers1)) * 100

    @classmethod
    def calculate_advanced_score(
        cls,
        answers1: List[str],
        answers2: List[str],
        question_categories: List[str] = None
    ) -> Dict:
        """
        Calculate detailed compatibility with category breakdown.

        Args:
            answers1: First person's answers
            answers2: Second person's answers
            question_categories: Category for each question

        Returns:
            Dictionary with overall score and category scores
        """
        if not question_categories:
            # Default categories if not provided
            question_categories = ['personality', 'energy', 'communication', 'values', 'vibe'] * (
                len(answers1) // 5 + 1
            )
            question_categories = question_categories[:len(answers1)]

        # Calculate matches per category
        category_matches = {cat: {'matches': 0, 'total': 0} for cat in cls.CATEGORIES}

        for q_cat, a1, a2 in zip(question_categories, answers1, answers2):
            if q_cat in category_matches:
                category_matches[q_cat]['total'] += 1
                if a1 == a2:
                    category_matches[q_cat]['matches'] += 1

        # Calculate category scores
        category_scores = {}
        weighted_sum = 0

        for cat, data in category_matches.items():
            if data['total'] > 0:
                score = (data['matches'] / data['total']) * 100
                category_scores[cat] = {
                    'score': round(score, 1),
                    'matches': data['matches'],
                    'total': data['total'],
                    'icon': cls.CATEGORIES[cat]['icon']
                }
                weighted_sum += score * cls.CATEGORIES[cat]['weight']
            else:
                category_scores[cat] = {
                    'score': 0,
                    'matches': 0,
                    'total': 0,
                    'icon': cls.CATEGORIES[cat]['icon']
                }

        overall_score = round(weighted_sum, 1)

        # Get compatibility level
        level = cls.get_compatibility_level(overall_score)

        return {
            'overall_score': overall_score,
            'categories': category_scores,
            'level': level,
            'total_questions': len(answers1),
            'total_matches': sum(1 for a1, a2 in zip(answers1, answers2) if a1 == a2)
        }

    @classmethod
    def get_compatibility_level(cls, score: float) -> Dict:
        """
        Get compatibility level details from score.

        Args:
            score: Compatibility score (0-100)

        Returns:
            Level information dictionary
        """
        for level in cls.LEVELS:
            if level['min'] <= score <= level['max']:
                return level
        return cls.LEVELS[0]  # Default to lowest level

    @staticmethod
    def generate_verdict(score: float, flames_result: str = None) -> str:
        """
        Generate a creative verdict message based on compatibility score.

        Args:
            score: Compatibility score
            flames_result: Optional FLAMES result for context

        Returns:
            Creative verdict message
        """
        verdicts = {
            'high': [
                "This connection is giving main character energy.",
                "The algorithm doesn't lie - this is special.",
                "Compatibility levels are off the charts!",
                "The stars aligned for this match.",
                "Netflix would make a series about this chemistry."
            ],
            'medium': [
                "Solid potential here - worth exploring!",
                "Good vibes detected, with room to grow.",
                "The foundation is strong, build on it.",
                "Interesting dynamic - keep the conversation going.",
                "There's definitely something here."
            ],
            'low': [
                "Sometimes opposites attract... sometimes they don't.",
                "The path less traveled - could be interesting.",
                "Different wavelengths, but that's okay!",
                "Not every connection is meant to be cosmic.",
                "Friendship might be the vibe here."
            ]
        }

        if score >= 70:
            return random.choice(verdicts['high'])
        elif score >= 50:
            return random.choice(verdicts['medium'])
        else:
            return random.choice(verdicts['low'])

    @classmethod
    def calculate_mystery_reveal_eligibility(
        cls,
        score: float,
        matching_answers: int,
        min_score: float = 65,
        min_matches: int = 5
    ) -> Tuple[bool, str]:
        """
        Check if users are eligible for mystery identity reveal.

        Args:
            score: Compatibility score
            matching_answers: Number of matching answers
            min_score: Minimum score required
            min_matches: Minimum matches required

        Returns:
            Tuple of (eligible: bool, reason: str)
        """
        if score >= min_score and matching_answers >= min_matches:
            return True, "Compatibility threshold reached! Identity reveal unlocked."

        reasons = []
        if score < min_score:
            needed = min_score - score
            reasons.append(f"Need {needed:.0f}% more compatibility")
        if matching_answers < min_matches:
            needed = min_matches - matching_answers
            reasons.append(f"Need {needed} more matching answers")

        return False, " | ".join(reasons)

    @staticmethod
    def get_relationship_advice(score: float, category_scores: Dict) -> List[str]:
        """
        Generate personalized relationship advice based on scores.

        Args:
            score: Overall compatibility score
            category_scores: Individual category scores

        Returns:
            List of advice strings
        """
        advice = []

        # Overall advice
        if score >= 80:
            advice.append("This is a rare and special connection - nurture it!")
        elif score >= 60:
            advice.append("Great potential - focus on your strongest categories.")
        else:
            advice.append("Every relationship is unique - embrace the differences.")

        # Category-specific advice
        for category, data in category_scores.items():
            if data['score'] < 50:
                if category == 'communication':
                    advice.append("Try different communication styles to find what works.")
                elif category == 'energy':
                    advice.append("Balance is key - find activities that energize both of you.")
                elif category == 'values':
                    advice.append("Understanding each other's values deepens connection.")

        return advice

    @classmethod
    def compare_personalities(cls, traits1: Dict, traits2: Dict) -> Dict:
        """
        Compare personality traits between two users.

        Args:
            traits1: First user's personality traits
            traits2: Second user's personality traits

        Returns:
            Comparison analysis
        """
        similarities = []
        differences = []

        for trait, value1 in traits1.items():
            value2 = traits2.get(trait)
            if value2:
                if value1 == value2:
                    similarities.append(trait)
                else:
                    differences.append({'trait': trait, 'values': [value1, value2]})

        compatibility_from_traits = (
            len(similarities) / (len(similarities) + len(differences)) * 100
            if similarities or differences else 0
        )

        return {
            'similarities': similarities,
            'differences': differences,
            'trait_compatibility': round(compatibility_from_traits, 1)
        }
