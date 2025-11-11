"""
SoulSync Arena - Main Flask Application
"""
import os
from flask import Flask, render_template, session
from flask_socketio import SocketIO
from config import config
from models.user import db
from routes import main_bp, game_bp, profile_bp, leaderboard_bp


def create_app(config_name='development'):
    """Application factory"""

    app = Flask(__name__)

    # Load configuration
    app.config.from_object(config[config_name])

    # Initialize extensions
    db.init_app(app)

    # Initialize SocketIO
    socketio = SocketIO(app, async_mode=app.config['SOCKETIO_ASYNC_MODE'])

    # Register blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(game_bp, url_prefix='/game')
    app.register_blueprint(profile_bp, url_prefix='/profile')
    app.register_blueprint(leaderboard_bp, url_prefix='/leaderboard')

    # Create database tables
    with app.app_context():
        db.create_all()
        # Initialize default achievements
        from init_db import init_achievements
        init_achievements()

    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return render_template('error.html', error_code=404, message="Page not found"), 404

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return render_template('error.html', error_code=500, message="Internal server error"), 500

    # Context processors
    @app.context_processor
    def inject_user():
        """Make current user available in templates"""
        user_id = session.get('user_id')
        if user_id:
            from models.user import User
            user = User.query.get(user_id)
            return {'current_user': user}
        return {'current_user': None}

    return app, socketio


if __name__ == '__main__':
    # Get configuration from environment
    config_name = os.environ.get('FLASK_ENV', 'development')

    # Create app and socketio
    app, socketio = create_app(config_name)

    # Run with SocketIO
    print("🌌 SoulSync Arena starting...")
    print(f"🔥 Mode: {config_name}")
    print("💫 Server running at http://localhost:5000")

    socketio.run(
        app,
        debug=app.config['DEBUG'],
        host='0.0.0.0',
        port=5000
    )
