"""
Main Routes - Home, Landing, About
"""
from flask import Blueprint, render_template, session, redirect, url_for, request, jsonify
from models.user import db, User
import uuid

bp = Blueprint('main', __name__)


@bp.route('/')
def index():
    """Landing page"""
    return render_template('index.html')


@bp.route('/start', methods=['GET', 'POST'])
def start():
    """Start a new game session"""
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')

        if not username:
            return jsonify({'error': 'Username required'}), 400

        # Create or get user
        user = User.query.filter_by(username=username).first()

        if not user:
            user = User(
                username=username,
                display_name=username
            )
            db.session.add(user)
            db.session.commit()

        # Update streak
        user.update_streak()
        db.session.commit()

        # Set session
        session['user_id'] = user.id
        session['username'] = user.username

        return jsonify({
            'success': True,
            'user': user.to_dict(),
            'redirect': url_for('main.mode_selection')
        })

    return render_template('start.html')


@bp.route('/mode')
def mode_selection():
    """Game mode selection"""
    if 'user_id' not in session:
        return redirect(url_for('main.start'))

    user = User.query.get(session['user_id'])
    return render_template('mode_selection.html', user=user)


@bp.route('/how-to-play')
def how_to_play():
    """How to play guide"""
    return render_template('how_to_play.html')


@bp.route('/about')
def about():
    """About page"""
    return render_template('about.html')


@bp.route('/logout')
def logout():
    """Logout"""
    session.clear()
    return redirect(url_for('main.index'))
