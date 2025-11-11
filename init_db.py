"""
Database Initialization Script
"""
from app import create_app
from models.user import db
from models.achievement import Achievement
from game_engine.gamification import GamificationEngine


def init_achievements():
    """Initialize default achievements in database"""

    # Check if achievements already exist
    if Achievement.query.count() > 0:
        return

    print("Initializing achievements...")

    achievements_data = GamificationEngine.ACHIEVEMENTS

    for achievement_id, data in achievements_data.items():
        achievement = Achievement(
            achievement_id=achievement_id,
            name=data['name'],
            description=data['description'],
            icon=data['icon'],
            xp_reward=data['xp'],
            category=data.get('category', 'general')
        )
        db.session.add(achievement)

    db.session.commit()
    print(f"✅ Created {len(achievements_data)} achievements")


def init_database():
    """Initialize the database"""
    app, _ = create_app('development')

    with app.app_context():
        # Drop all tables (use with caution!)
        # db.drop_all()

        # Create all tables
        db.create_all()
        print("✅ Database tables created")

        # Initialize achievements
        init_achievements()

        print("🎉 Database initialization complete!")


if __name__ == '__main__':
    init_database()
