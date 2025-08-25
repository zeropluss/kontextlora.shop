// KontextLora Gaming - Main JavaScript

// DOM Ready
document.addEventListener('DOMContentLoaded', function() {
    // Mobile Menu Toggle
    const menuToggle = document.querySelector('.menu-toggle');
    const navMenu = document.querySelector('.nav-menu');
    
    if (menuToggle) {
        menuToggle.addEventListener('click', function() {
            navMenu.classList.toggle('active');
        });
    }
    
    // Game Frame Functionality
    initializeGameFrames();
    
    // Smooth Scrolling
    initializeSmoothScrolling();
    
    // Lazy Loading
    initializeLazyLoading();
});

// Initialize Game Frames
function initializeGameFrames() {
    const gameFrames = document.querySelectorAll('.game-frame iframe');
    
    gameFrames.forEach(iframe => {
        // Add loading indicator
        iframe.addEventListener('load', function() {
            this.classList.add('loaded');
            const loader = this.parentElement.querySelector('.loading');
            if (loader) {
                loader.remove();
            }
        });
    });
    
    // Fullscreen functionality
    const fullscreenBtns = document.querySelectorAll('.fullscreen-btn');
    fullscreenBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            const iframe = this.closest('.game-container').querySelector('iframe');
            if (iframe.requestFullscreen) {
                iframe.requestFullscreen();
            } else if (iframe.mozRequestFullScreen) {
                iframe.mozRequestFullScreen();
            } else if (iframe.webkitRequestFullscreen) {
                iframe.webkitRequestFullscreen();
            } else if (iframe.msRequestFullscreen) {
                iframe.msRequestFullscreen();
            }
        });
    });
    
    // Refresh game functionality
    const refreshBtns = document.querySelectorAll('.refresh-btn');
    refreshBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            const iframe = this.closest('.game-container').querySelector('iframe');
            const src = iframe.src;
            iframe.src = '';
            setTimeout(() => {
                iframe.src = src;
            }, 100);
        });
    });
}

// Smooth Scrolling
function initializeSmoothScrolling() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

// Lazy Loading for Images
function initializeLazyLoading() {
    const lazyImages = document.querySelectorAll('img[data-src]');
    
    if ('IntersectionObserver' in window) {
        const imageObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src;
                    img.classList.add('loaded');
                    imageObserver.unobserve(img);
                }
            });
        });
        
        lazyImages.forEach(img => imageObserver.observe(img));
    } else {
        // Fallback for browsers that don't support IntersectionObserver
        lazyImages.forEach(img => {
            img.src = img.dataset.src;
        });
    }
}

// Game Search Functionality
function searchGames(query) {
    const gameCards = document.querySelectorAll('.game-card');
    const searchQuery = query.toLowerCase();
    
    gameCards.forEach(card => {
        const title = card.querySelector('.game-card-title').textContent.toLowerCase();
        const category = card.querySelector('.game-card-category').textContent.toLowerCase();
        
        if (title.includes(searchQuery) || category.includes(searchQuery)) {
            card.style.display = 'block';
        } else {
            card.style.display = 'none';
        }
    });
}

// Filter Games by Category
function filterGamesByCategory(category) {
    const gameCards = document.querySelectorAll('.game-card');
    
    gameCards.forEach(card => {
        const cardCategory = card.querySelector('.game-card-category').textContent.toLowerCase();
        
        if (category === 'all' || cardCategory === category.toLowerCase()) {
            card.style.display = 'block';
        } else {
            card.style.display = 'none';
        }
    });
}

// Add to favorites (localStorage)
function toggleFavorite(gameId) {
    let favorites = JSON.parse(localStorage.getItem('favoriteGames') || '[]');
    
    if (favorites.includes(gameId)) {
        favorites = favorites.filter(id => id !== gameId);
    } else {
        favorites.push(gameId);
    }
    
    localStorage.setItem('favoriteGames', JSON.stringify(favorites));
    updateFavoriteButtons();
}

// Update favorite buttons
function updateFavoriteButtons() {
    const favorites = JSON.parse(localStorage.getItem('favoriteGames') || '[]');
    const favoriteButtons = document.querySelectorAll('.favorite-btn');
    
    favoriteButtons.forEach(btn => {
        const gameId = btn.dataset.gameId;
        if (favorites.includes(gameId)) {
            btn.classList.add('active');
            btn.innerHTML = '❤️';
        } else {
            btn.classList.remove('active');
            btn.innerHTML = '🤍';
        }
    });
}

// Analytics tracking (placeholder for actual implementation)
function trackGamePlay(gameId, gameName) {
    console.log(`Game played: ${gameName} (${gameId})`);
    // Add your analytics tracking code here
}

// Share functionality
function shareGame(url, title) {
    if (navigator.share) {
        navigator.share({
            title: title,
            url: url
        }).catch(console.error);
    } else {
        // Fallback to copying URL
        navigator.clipboard.writeText(url).then(() => {
            alert('Game link copied to clipboard!');
        }).catch(console.error);
    }
}

// Utility Functions
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Export functions for use in other scripts
window.GameHub = {
    searchGames,
    filterGamesByCategory,
    toggleFavorite,
    trackGamePlay,
    shareGame
};