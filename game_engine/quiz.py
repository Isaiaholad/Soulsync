"""
Quiz Engine
Dynamic personality and compatibility question system
"""
import random
from typing import List, Dict, Optional


class QuizEngine:
    """Manage quiz questions and answer collection"""

    # Question bank organized by category
    QUESTIONS = {
        'personality': [
            {
                'id': 'p1',
                'question': 'Pick your vibe:',
                'options': ['Night Owl 🌙', 'Early Bird 🌅'],
                'category': 'personality'
            },
            {
                'id': 'p2',
                'question': 'In a group, you are:',
                'options': ['The Leader 👑', 'The Supporter 🤝', 'The Observer 👀'],
                'category': 'personality'
            },
            {
                'id': 'p3',
                'question': 'Your ideal weekend:',
                'options': ['Adventure 🏔️', 'Chill at Home 🛋️', 'Social Hangout 🎉'],
                'category': 'personality'
            },
            {
                'id': 'p4',
                'question': 'You make decisions by:',
                'options': ['Logic 🧠', 'Feelings ❤️', 'Gut Instinct ⚡'],
                'category': 'personality'
            },
            {
                'id': 'p5',
                'question': 'Your approach to problems:',
                'options': ['Plan Everything 📋', 'Go With Flow 🌊', 'Wing It 🎲'],
                'category': 'personality'
            }
        ],
        'energy': [
            {
                'id': 'e1',
                'question': 'Energy level most days:',
                'options': ['High Energy ⚡', 'Balanced ♾️', 'Calm & Steady 🌿'],
                'category': 'energy'
            },
            {
                'id': 'e2',
                'question': 'Ideal party size:',
                'options': ['Big Crowd 🎊', 'Small Group 👥', 'Just Chill Solo 🧘'],
                'category': 'energy'
            },
            {
                'id': 'e3',
                'question': 'After a long day:',
                'options': ['Need People 👫', 'Need Alone Time 🚪', 'Depends 🤷'],
                'category': 'energy'
            },
            {
                'id': 'e4',
                'question': 'Your natural pace:',
                'options': ['Fast & Intense 🏃', 'Moderate 🚶', 'Slow & Steady 🐢'],
                'category': 'energy'
            }
        ],
        'communication': [
            {
                'id': 'c1',
                'question': 'Preferred communication:',
                'options': ['Text 📱', 'Voice Call 📞', 'Video Call 📹', 'In Person 👋'],
                'category': 'communication'
            },
            {
                'id': 'c2',
                'question': 'Texting style:',
                'options': ['Instant Reply ⚡', 'When I Can ⏰', 'Take My Time 🐌'],
                'category': 'communication'
            },
            {
                'id': 'c3',
                'question': 'Sharing feelings:',
                'options': ['Open Book 📖', 'Selective 🔐', 'Very Private 🤐'],
                'category': 'communication'
            },
            {
                'id': 'c4',
                'question': 'During conflict:',
                'options': ['Talk It Out 💬', 'Need Space First 🌌', 'Avoid It 🙈'],
                'category': 'communication'
            }
        ],
        'values': [
            {
                'id': 'v1',
                'question': 'Most important to you:',
                'options': ['Loyalty 🤝', 'Honesty 💯', 'Fun 🎉', 'Growth 🌱'],
                'category': 'values'
            },
            {
                'id': 'v2',
                'question': 'Deal breaker:',
                'options': ['Dishonesty 🚫', 'Disrespect 😤', 'Boring 😴', 'Unreliable ⏰'],
                'category': 'values'
            },
            {
                'id': 'v3',
                'question': 'Success means:',
                'options': ['Happiness 😊', 'Achievement 🏆', 'Impact 🌍', 'Freedom 🦅'],
                'category': 'values'
            }
        ],
        'vibe': [
            {
                'id': 'vb1',
                'question': 'Your aesthetic:',
                'options': ['Dark & Moody 🌑', 'Bright & Colorful 🌈', 'Minimal & Clean ⚪', 'Chaotic Fun 🎨'],
                'category': 'vibe'
            },
            {
                'id': 'vb2',
                'question': 'Music mood:',
                'options': ['Upbeat Pop 🎵', 'Chill Vibes 🎧', 'Deep & Emotional 🎼', 'Whatever Fits 🎶'],
                'category': 'vibe'
            },
            {
                'id': 'vb3',
                'question': 'Humor style:',
                'options': ['Sarcastic 😏', 'Wholesome 😊', 'Dark 😈', 'Memes Only 🤡'],
                'category': 'vibe'
            },
            {
                'id': 'vb4',
                'question': 'Food vibe:',
                'options': ['Adventurous 🌶️', 'Comfort Food 🍕', 'Healthy 🥗', 'Sweet Tooth 🍰'],
                'category': 'vibe'
            }
        ]
    }

    # Quick "This or That" questions for speed rounds
    QUICK_QUESTIONS = [
        {'question': 'Coffee or Tea?', 'options': ['Coffee ☕', 'Tea 🍵']},
        {'question': 'Beach or Mountains?', 'options': ['Beach 🏖️', 'Mountains ⛰️']},
        {'question': 'Cats or Dogs?', 'options': ['Cats 🐱', 'Dogs 🐶']},
        {'question': 'Summer or Winter?', 'options': ['Summer ☀️', 'Winter ❄️']},
        {'question': 'Sweet or Savory?', 'options': ['Sweet 🍭', 'Savory 🧂']},
        {'question': 'Early or Late?', 'options': ['Early 🌅', 'Late 🌙']},
        {'question': 'Text or Call?', 'options': ['Text 📱', 'Call 📞']},
        {'question': 'Plan or Spontaneous?', 'options': ['Plan 📋', 'Spontaneous 🎲']},
    ]

    @classmethod
    def generate_quiz(
        cls,
        length: int = 10,
        categories: Optional[List[str]] = None,
        mode: str = 'balanced'
    ) -> List[Dict]:
        """
        Generate a quiz with specified length and categories.

        Args:
            length: Number of questions
            categories: Specific categories to include (None = all)
            mode: 'balanced', 'quick', or 'deep'

        Returns:
            List of question dictionaries
        """
        if mode == 'quick':
            # Use only quick questions
            questions = random.sample(
                cls.QUICK_QUESTIONS,
                min(length, len(cls.QUICK_QUESTIONS))
            )
            # Add IDs and category
            for i, q in enumerate(questions):
                q['id'] = f'quick_{i}'
                q['category'] = 'vibe'
            return questions

        # Get questions from specified categories
        if categories:
            available = []
            for cat in categories:
                if cat in cls.QUESTIONS:
                    available.extend(cls.QUESTIONS[cat])
        else:
            # Use all categories
            available = []
            for cat_questions in cls.QUESTIONS.values():
                available.extend(cat_questions)

        # Sample questions
        if length >= len(available):
            selected = available
        else:
            if mode == 'balanced':
                # Try to balance across categories
                selected = []
                cats = categories or list(cls.QUESTIONS.keys())
                per_category = length // len(cats)
                remainder = length % len(cats)

                for i, cat in enumerate(cats):
                    cat_questions = cls.QUESTIONS.get(cat, [])
                    count = per_category + (1 if i < remainder else 0)
                    selected.extend(random.sample(
                        cat_questions,
                        min(count, len(cat_questions))
                    ))
            else:
                # Random selection
                selected = random.sample(available, length)

        # Shuffle final selection
        random.shuffle(selected)
        return selected

    @classmethod
    def get_question_categories(cls, questions: List[Dict]) -> List[str]:
        """
        Extract categories from question list.

        Args:
            questions: List of question dictionaries

        Returns:
            List of category strings
        """
        return [q.get('category', 'general') for q in questions]

    @staticmethod
    def validate_answer(question: Dict, answer: str) -> bool:
        """
        Validate if answer is valid for question.

        Args:
            question: Question dictionary
            answer: User's answer

        Returns:
            True if valid
        """
        return answer in question.get('options', [])

    @classmethod
    def get_quiz_by_mode(cls, mode: str) -> List[Dict]:
        """
        Get a pre-configured quiz for a specific game mode.

        Args:
            mode: Game mode identifier

        Returns:
            List of questions
        """
        mode_configs = {
            'romance': {
                'length': 10,
                'categories': ['personality', 'communication', 'values', 'vibe']
            },
            'friendship': {
                'length': 8,
                'categories': ['personality', 'energy', 'vibe']
            },
            'quick': {
                'length': 5,
                'mode': 'quick'
            },
            'deep': {
                'length': 15,
                'categories': ['personality', 'communication', 'values', 'energy', 'vibe']
            },
            'mystery': {
                'length': 12,
                'mode': 'balanced'
            }
        }

        config = mode_configs.get(mode, {'length': 10})
        return cls.generate_quiz(**config)

    @staticmethod
    def calculate_time_estimate(question_count: int) -> str:
        """
        Estimate quiz completion time.

        Args:
            question_count: Number of questions

        Returns:
            Human-readable time estimate
        """
        seconds_per_question = 10
        total_seconds = question_count * seconds_per_question

        if total_seconds < 60:
            return f"{total_seconds} seconds"
        else:
            minutes = total_seconds // 60
            return f"{minutes} minute{'s' if minutes != 1 else ''}"

    @classmethod
    def add_custom_question(
        cls,
        category: str,
        question: str,
        options: List[str],
        question_id: Optional[str] = None
    ) -> Dict:
        """
        Create a custom question.

        Args:
            category: Question category
            question: Question text
            options: List of answer options
            question_id: Optional custom ID

        Returns:
            Question dictionary
        """
        if not question_id:
            question_id = f'custom_{random.randint(1000, 9999)}'

        return {
            'id': question_id,
            'question': question,
            'options': options,
            'category': category
        }
