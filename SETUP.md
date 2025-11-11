# 🌌 SoulSync Arena - Setup Guide

Complete setup instructions for running the SoulSync Arena game engine.

---

## 📋 Prerequisites

- **Python 3.8+** installed
- **pip** package manager
- **Git** (for version control)
- **Optional**: Virtual environment tool (venv, virtualenv, or conda)

---

## 🚀 Quick Start (5 minutes)

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/soulsync-arena.git
cd soulsync-arena
```

### 2. Create Virtual Environment

```bash
# Using venv (recommended)
python -m venv venv

# Activate on Linux/Mac
source venv/bin/activate

# Activate on Windows
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize Database

```bash
python init_db.py
```

Expected output:
```
✅ Database tables created
Initializing achievements...
✅ Created 12 achievements
🎉 Database initialization complete!
```

### 5. Run the Application

```bash
python app.py
```

You should see:
```
🌌 SoulSync Arena starting...
🔥 Mode: development
💫 Server running at http://localhost:5000
```

### 6. Open in Browser

Navigate to: **http://localhost:5000**

🎉 You're ready to play!

---

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory (optional):

```env
# Flask Configuration
FLASK_ENV=development
SECRET_KEY=your-secret-key-here

# Database (optional - defaults to SQLite)
DATABASE_URL=sqlite:///soulsync.db

# For production
# DATABASE_URL=postgresql://user:password@localhost/soulsync

# Game Settings (optional - uses defaults from config.py)
MIN_COMPATIBILITY_FOR_REVEAL=65
MATCHES_NEEDED_FOR_REVEAL=5
XP_PER_MATCH=10
```

### Config Files

- **config.py** - Main configuration (XP, achievements, badges)
- **app.py** - Flask application factory
- **init_db.py** - Database initialization

---

## 📁 Project Structure Explained

```
soulsync-arena/
├── app.py                 # Main Flask application
├── config.py              # Configuration settings
├── init_db.py             # Database initialization
├── requirements.txt       # Python dependencies
│
├── game_engine/           # Core game logic
│   ├── flames.py          # FLAMES algorithm
│   ├── compatibility.py   # Compatibility scoring
│   ├── quiz.py            # Quiz system
│   ├── mystery.py         # Mystery mode logic
│   └── gamification.py    # XP, badges, achievements
│
├── models/                # Database models
│   ├── user.py            # User model
│   ├── match.py           # Match/Game model
│   └── achievement.py     # Achievement models
│
├── routes/                # Flask routes/blueprints
│   ├── main.py            # Home, landing pages
│   ├── game.py            # Game modes
│   ├── profile.py         # User profiles
│   └── leaderboard.py     # Rankings
│
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   ├── index.html         # Landing page
│   ├── game/              # Game templates
│   │   ├── flames.html
│   │   ├── quiz.html
│   │   └── result.html
│   └── components/        # Reusable components
│
└── static/                # Static files
    ├── css/
    │   └── style.css      # Custom styles
    └── js/
        └── game.js        # Game JavaScript
```

---

## 🎮 Game Features

### 1. FLAMES Mode
Classic name-based compatibility calculator with AI-enhanced results.

**How to Play:**
1. Go to FLAMES mode
2. Enter two names
3. Get FLAMES result (Friends, Lovers, Affection, Marriage, Enemies, Soulmates)
4. Take compatibility quiz
5. View detailed analysis

### 2. Mystery Mode
Anonymous matching with identity reveals at high compatibility.

**How to Play:**
1. Choose Mystery Mode
2. Select a mask (Ghost, Panther, Star, Joker, Lover)
3. Take compatibility quiz anonymously
4. Unlock identity reveal at 65%+ compatibility

### 3. Quick Match
Fast-paced this-or-that questions for rapid compatibility checks.

### 4. Gamification
- **XP System**: Earn experience points for matches
- **Levels**: Level up by earning XP
- **Badges**: Unlock badges (Lover, Friend Maker, Chaos King, etc.)
- **Achievements**: Complete challenges
- **Streaks**: Daily login streaks with XP multipliers
- **Leaderboards**: Compete globally

---

## 🗄️ Database

### SQLite (Default)

The app uses SQLite by default. Database file: `soulsync.db`

No additional setup required!

### PostgreSQL (Production)

For production, use PostgreSQL:

```bash
# Install psycopg2
pip install psycopg2-binary

# Set DATABASE_URL in .env
DATABASE_URL=postgresql://user:password@localhost/soulsync
```

### Database Models

- **User**: Player profiles, stats, XP, levels
- **Match**: Game sessions, scores, results
- **Achievement**: Achievement definitions
- **UserAchievement**: User's earned achievements
- **Badge**: Badge definitions
- **UserBadge**: User's badges with levels

---

## 🧪 Testing

### Run Tests

```bash
# Install test dependencies
pip install pytest pytest-flask pytest-cov

# Run tests
pytest

# With coverage
pytest --cov=.
```

### Test Files

Create tests in `tests/` directory:
- `test_flames.py` - FLAMES algorithm tests
- `test_compatibility.py` - Compatibility engine tests
- `test_routes.py` - Route tests

---

## 🚀 Deployment

### Option 1: Heroku

```bash
# Create Heroku app
heroku create soulsync-arena

# Add PostgreSQL
heroku addons:create heroku-postgresql:hobby-dev

# Set environment variables
heroku config:set SECRET_KEY=your-secret-key
heroku config:set FLASK_ENV=production

# Deploy
git push heroku main

# Initialize database
heroku run python init_db.py
```

### Option 2: Railway

1. Connect GitHub repository
2. Set environment variables
3. Deploy automatically

### Option 3: Docker

```bash
# Build image
docker build -t soulsync-arena .

# Run container
docker run -p 5000:5000 soulsync-arena
```

---

## 🔐 Security Checklist

- [ ] Change `SECRET_KEY` in production
- [ ] Use environment variables for sensitive data
- [ ] Enable HTTPS in production
- [ ] Set up CORS properly if using API
- [ ] Implement rate limiting for API endpoints
- [ ] Add input validation and sanitization
- [ ] Use strong password hashing (if adding auth)

---

## 🐛 Troubleshooting

### Issue: Database errors on startup

**Solution:**
```bash
# Delete database and reinitialize
rm soulsync.db
python init_db.py
```

### Issue: Import errors

**Solution:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Reinstall requirements
pip install -r requirements.txt
```

### Issue: Port 5000 already in use

**Solution:**
```python
# Edit app.py, change port
socketio.run(app, port=5001)  # Use different port
```

### Issue: Static files not loading

**Solution:**
```bash
# Clear browser cache
# Or use hard refresh (Ctrl+Shift+R)
```

---

## 📚 API Documentation

### Endpoints

#### **POST /start**
Create or login user session

**Request:**
```json
{
  "username": "player1"
}
```

**Response:**
```json
{
  "success": true,
  "user": {...},
  "redirect": "/mode"
}
```

#### **POST /game/flames**
Calculate FLAMES result

**Request:**
```json
{
  "name1": "Alice",
  "name2": "Bob"
}
```

**Response:**
```json
{
  "success": true,
  "result": {
    "result": "Soulmates",
    "emoji": "💞",
    "compatibility_score": 87,
    ...
  }
}
```

---

## 🛠️ Development Tips

### Adding New Quiz Questions

Edit `game_engine/quiz.py`:

```python
QUESTIONS = {
    'your_category': [
        {
            'id': 'q1',
            'question': 'Your question?',
            'options': ['Option 1', 'Option 2'],
            'category': 'your_category'
        }
    ]
}
```

### Adding New Achievements

Edit `game_engine/gamification.py`:

```python
ACHIEVEMENTS = {
    'your_achievement': {
        'id': 'your_achievement',
        'name': 'Achievement Name',
        'description': 'Description',
        'icon': '🏆',
        'xp': 100,
        'requirement': {'matches': 10}
    }
}
```

### Customizing XP Rewards

Edit `config.py`:

```python
XP_REWARDS = {
    'match_completed': 10,
    'high_compatibility': 25,
    # Add more...
}
```

---

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

---

## 📄 License

MIT License - See LICENSE file

---

## 🆘 Support

- **Documentation**: Check README.md
- **Issues**: GitHub Issues
- **Questions**: Discussions tab

---

## 🎉 What's Next?

- [ ] Add user authentication
- [ ] Implement real-time multiplayer
- [ ] Add AI-generated compatibility insights
- [ ] Create mobile app version
- [ ] Add social sharing features
- [ ] Implement tournaments
- [ ] Add voice/video chat for mystery reveals

---

**Happy Matching! 🔥💘✨**
