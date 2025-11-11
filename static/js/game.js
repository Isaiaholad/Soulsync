// SoulSync Arena - Game JavaScript

// Achievement notification
function showAchievement(achievement) {
    const popup = document.createElement('div');
    popup.className = 'achievement-popup';
    popup.innerHTML = `
        <div class="flex items-center space-x-4">
            <div class="text-4xl">${achievement.icon}</div>
            <div>
                <div class="font-bold text-lg">Achievement Unlocked!</div>
                <div class="text-white text-opacity-90">${achievement.name}</div>
                <div class="text-sm text-white text-opacity-70">+${achievement.xp} XP</div>
            </div>
        </div>
    `;

    document.body.appendChild(popup);

    setTimeout(() => {
        popup.classList.add('show');
    }, 100);

    setTimeout(() => {
        popup.classList.remove('show');
        setTimeout(() => {
            popup.remove();
        }, 500);
    }, 4000);
}

// Level up notification
function showLevelUp(newLevel) {
    const popup = document.createElement('div');
    popup.className = 'achievement-popup';
    popup.innerHTML = `
        <div class="text-center">
            <div class="text-5xl mb-2">🎉</div>
            <div class="font-bold text-2xl">Level Up!</div>
            <div class="text-3xl font-bold text-yellow-400">Level ${newLevel}</div>
        </div>
    `;

    document.body.appendChild(popup);

    setTimeout(() => {
        popup.classList.add('show');
    }, 100);

    setTimeout(() => {
        popup.classList.remove('show');
        setTimeout(() => {
            popup.remove();
        }, 500);
    }, 4000);
}

// Animate compatibility meter
function animateCompatibilityMeter(score, elementId) {
    const meter = document.getElementById(elementId);
    if (!meter) return;

    const indicator = meter.querySelector('.compat-indicator');
    if (indicator) {
        indicator.style.left = `${score}%`;
    }
}

// Confetti animation (simple version)
function triggerConfetti() {
    // Create multiple confetti pieces
    for (let i = 0; i < 50; i++) {
        createConfettiPiece();
    }
}

function createConfettiPiece() {
    const confetti = document.createElement('div');
    const colors = ['#ec4899', '#8b5cf6', '#3b82f6', '#fbbf24', '#10b981'];
    const randomColor = colors[Math.floor(Math.random() * colors.length)];

    confetti.style.cssText = `
        position: fixed;
        width: 10px;
        height: 10px;
        background: ${randomColor};
        top: -10px;
        left: ${Math.random() * 100}%;
        opacity: 1;
        z-index: 9999;
    `;

    document.body.appendChild(confetti);

    const fallDuration = Math.random() * 3 + 2;
    const fallDistance = Math.random() * window.innerHeight + window.innerHeight;
    const sway = Math.random() * 100 - 50;

    anime({
        targets: confetti,
        translateY: fallDistance,
        translateX: sway,
        rotate: Math.random() * 720,
        opacity: [1, 0],
        duration: fallDuration * 1000,
        easing: 'linear',
        complete: () => {
            confetti.remove();
        }
    });
}

// Quiz timer
function startQuizTimer(duration, displayElement) {
    let timeLeft = duration;

    const timerInterval = setInterval(() => {
        const minutes = Math.floor(timeLeft / 60);
        const seconds = timeLeft % 60;

        displayElement.textContent = `${minutes}:${seconds.toString().padStart(2, '0')}`;

        if (timeLeft <= 0) {
            clearInterval(timerInterval);
            alert('Time is up!');
        }

        timeLeft--;
    }, 1000);

    return timerInterval;
}

// Progress bar animation
function updateProgressBar(current, total, elementId) {
    const progressBar = document.getElementById(elementId);
    if (!progressBar) return;

    const percentage = (current / total) * 100;
    const fill = progressBar.querySelector('.progress-fill');

    if (fill) {
        fill.style.width = `${percentage}%`;
    }
}

// Local storage utilities
const Storage = {
    set: (key, value) => {
        localStorage.setItem(key, JSON.stringify(value));
    },
    get: (key) => {
        const item = localStorage.getItem(key);
        return item ? JSON.parse(item) : null;
    },
    remove: (key) => {
        localStorage.removeItem(key);
    }
};

// API helper
async function apiCall(url, method = 'GET', data = null) {
    const options = {
        method,
        headers: {
            'Content-Type': 'application/json'
        }
    };

    if (data) {
        options.body = JSON.stringify(data);
    }

    try {
        const response = await fetch(url, options);
        return await response.json();
    } catch (error) {
        console.error('API call failed:', error);
        throw error;
    }
}

// Initialize animations on page load
document.addEventListener('DOMContentLoaded', () => {
    // Fade in animation for main content
    anime({
        targets: 'main',
        opacity: [0, 1],
        translateY: [20, 0],
        duration: 800,
        easing: 'easeOutQuad'
    });
});

// Export utilities for global use
window.SoulSync = {
    showAchievement,
    showLevelUp,
    animateCompatibilityMeter,
    triggerConfetti,
    startQuizTimer,
    updateProgressBar,
    Storage,
    apiCall
};
