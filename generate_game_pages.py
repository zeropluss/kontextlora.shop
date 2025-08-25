import json
import os

# Load selected games
with open('selected_games.json', 'r') as f:
    games = json.load(f)

# Create games directory if it doesn't exist
os.makedirs('games', exist_ok=True)

# HTML template for game pages
game_page_template = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    
    <!-- SEO Meta Tags -->
    <title>{name} - Play Free Online | KontextLora Gaming</title>
    <meta name="description" content="Play {name} free online at KontextLora Gaming. {description} No download required - play instantly in your browser!">
    <meta name="keywords" content="{name}, {category} games, online games, free games, browser games, HTML5 games, play {name} online">
    <meta name="author" content="KontextLora Gaming">
    <meta name="robots" content="index, follow">
    <meta name="language" content="English">
    
    <!-- Open Graph Meta Tags -->
    <meta property="og:title" content="{name} - Play Free Online">
    <meta property="og:description" content="{description}">
    <meta property="og:image" content="{cover_image}">
    <meta property="og:url" content="https://kontextlora.shop/games/{slug}.html">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="KontextLora Gaming">
    
    <!-- Twitter Card Meta Tags -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{name} - Play Free Online">
    <meta name="twitter:description" content="{description}">
    <meta name="twitter:image" content="{cover_image}">
    
    <!-- Canonical URL -->
    <link rel="canonical" href="https://kontextlora.shop/games/{slug}.html">
    
    <!-- Favicon -->
    <link rel="icon" type="image/x-icon" href="/favicon.ico">
    
    <!-- Stylesheet -->
    <link rel="stylesheet" href="/assets/css/main.css">
    
    <!-- Schema.org Structured Data -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "Game",
        "name": "{name}",
        "description": "{description}",
        "url": "https://kontextlora.shop/games/{slug}.html",
        "image": "{cover_image}",
        "genre": "{category}",
        "publisher": {{
            "@type": "Organization",
            "name": "KontextLora Gaming"
        }},
        "aggregateRating": {{
            "@type": "AggregateRating",
            "ratingValue": "{rating_display}",
            "bestRating": "5",
            "worstRating": "1",
            "ratingCount": "{rating_count}"
        }}
    }}
    </script>
</head>
<body>
    <!-- Header -->
    <header class="site-header">
        <div class="container">
            <div class="header-content">
                <a href="/" class="logo">KontextLora Gaming</a>
                <button class="menu-toggle" aria-label="Toggle menu">☰</button>
                <nav>
                    <ul class="nav-menu">
                        <li><a href="/">Home</a></li>
                        <li><a href="/games">All Games</a></li>
                        <li><a href="/blog">Blog</a></li>
                        <li><a href="/about.html">About</a></li>
                        <li><a href="/contact.html">Contact</a></li>
                    </ul>
                </nav>
            </div>
        </div>
    </header>
    
    <!-- Breadcrumb -->
    <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
            <ol>
                <li><a href="/">Home</a></li>
                <li><a href="/games">Games</a></li>
                <li><a href="/games/category/{category_slug}.html">{category_display}</a></li>
                <li aria-current="page">{name}</li>
            </ol>
        </nav>
    </div>
    
    <!-- Game Section -->
    <section class="section">
        <div class="container">
            <h1 class="text-center mb-3">{name}</h1>
            
            <div class="game-container">
                <div class="game-frame">
                    <iframe 
                        src="{embed_url}"
                        width="{width}" 
                        height="{height}"
                        frameborder="0"
                        allowfullscreen
                        loading="lazy"
                        title="{name} - {category} Game">
                    </iframe>
                </div>
                
                <div class="game-controls">
                    <button class="btn btn-primary fullscreen-btn">Fullscreen</button>
                    <button class="btn btn-secondary refresh-btn">Restart Game</button>
                    <button class="btn btn-secondary favorite-btn" data-game-id="{id}">Add to Favorites</button>
                </div>
            </div>
            
            <!-- Game Information -->
            <div class="game-info-section">
                <div class="game-meta">
                    <span class="game-card-category">{category_display}</span>
                    <span class="rating">Rating: {stars} ({rating_display}/5)</span>
                    <span class="plays">Played {plays_count} times</span>
                </div>
                
                <h2>About {name}</h2>
                <p class="game-description">{description}</p>
                
                <h3>How to Play {name}</h3>
                <ul>
                    <li>Use keyboard arrows or mouse to control your character</li>
                    <li>Follow the on-screen instructions for specific controls</li>
                    <li>Complete objectives to advance through levels</li>
                    <li>Collect power-ups and bonuses for higher scores</li>
                </ul>
                
                <h3>Game Features</h3>
                <ul>
                    <li>Free to play - no download required</li>
                    <li>Works on all modern browsers</li>
                    <li>{orientation_display} gameplay</li>
                    <li>Suitable for all ages</li>
                    <li>Save your progress automatically</li>
                </ul>
                
                <h3>Tips and Strategies</h3>
                <ul>
                    <li>Practice makes perfect - keep playing to improve your skills</li>
                    <li>Learn the patterns and timing for better performance</li>
                    <li>Use power-ups strategically for maximum effect</li>
                    <li>Challenge friends to beat your high score</li>
                </ul>
            </div>
            
            <!-- Related Games -->
            <div class="related-games mt-4">
                <h2>More Games You Might Like</h2>
                <div class="games-grid">
                    {related_games}
                </div>
            </div>
        </div>
    </section>
    
    <!-- Footer -->
    <footer class="site-footer">
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h4>About KontextLora</h4>
                    <p>Your destination for free online gaming. Play instantly in your browser with no downloads required.</p>
                </div>
                
                <div class="footer-section">
                    <h4>Quick Links</h4>
                    <ul class="footer-links">
                        <li><a href="/">Home</a></li>
                        <li><a href="/games">All Games</a></li>
                        <li><a href="/blog">Blog</a></li>
                        <li><a href="/about.html">About Us</a></li>
                        <li><a href="/contact.html">Contact</a></li>
                    </ul>
                </div>
                
                <div class="footer-section">
                    <h4>Legal</h4>
                    <ul class="footer-links">
                        <li><a href="/privacy.html">Privacy Policy</a></li>
                        <li><a href="/terms.html">Terms of Service</a></li>
                        <li><a href="/disclaimer.html">Disclaimer</a></li>
                        <li><a href="/cookies.html">Cookie Policy</a></li>
                    </ul>
                </div>
                
                <div class="footer-section">
                    <h4>Connect With Us</h4>
                    <p>Follow us for game updates and news!</p>
                    <p>Email: contact@kontextlora.shop</p>
                </div>
            </div>
            
            <div class="footer-bottom">
                <p>&copy; 2024 KontextLora Gaming. All rights reserved.</p>
            </div>
        </div>
    </footer>
    
    <!-- JavaScript -->
    <script src="/assets/js/main.js"></script>
    
    <!-- Additional Styles -->
    <style>
    .game-info-section {{
        margin-top: 2rem;
        background: var(--bg-secondary);
        padding: 2rem;
        border-radius: 12px;
        box-shadow: 0 2px 8px var(--shadow);
    }}
    
    .game-meta {{
        display: flex;
        gap: 1.5rem;
        flex-wrap: wrap;
        margin-bottom: 1.5rem;
        align-items: center;
    }}
    
    .game-meta span {{
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
    }}
    
    .rating {{
        color: var(--warning);
    }}
    
    .plays {{
        color: var(--text-secondary);
    }}
    
    .game-description {{
        font-size: 1.125rem;
        line-height: 1.8;
        margin-bottom: 2rem;
    }}
    
    .game-info-section h3 {{
        margin-top: 2rem;
        margin-bottom: 1rem;
        color: var(--primary);
    }}
    
    .game-info-section ul {{
        list-style: none;
        padding-left: 0;
    }}
    
    .game-info-section li {{
        padding-left: 1.5rem;
        margin-bottom: 0.5rem;
        position: relative;
    }}
    
    .game-info-section li:before {{
        content: "▸";
        position: absolute;
        left: 0;
        color: var(--primary);
    }}
    
    .related-games {{
        margin-top: 3rem;
    }}
    </style>
</body>
</html>'''

# Related games template
related_game_template = '''
<div class="game-card">
    <img src="{cover_image}" alt="{name}" class="game-card-image" loading="lazy">
    <div class="game-card-content">
        <h3 class="game-card-title">{name}</h3>
        <span class="game-card-category">{category}</span>
        <p class="game-card-description">{description_short}</p>
        <a href="/games/{slug}.html" class="btn btn-primary">Play Now</a>
    </div>
</div>'''

# Generate pages for each game
for i, game in enumerate(games):
    # Calculate display values
    rating_value = game['rating'] * 5  # Convert to 5-star scale
    rating_display = f"{rating_value:.1f}"
    stars = '⭐' * int(rating_value) + '☆' * (5 - int(rating_value))
    rating_count = int(100 + (game['rating'] * 1000))  # Simulated rating count
    plays_count = f"{int(1000 + (game['rating'] * 10000)):,}"
    
    # Category formatting
    category_display = game['category'].replace('-', ' ').title()
    category_slug = game['category'].lower().replace(' ', '-')
    
    # Orientation display
    orientation_display = "Portrait" if game['orientation'] == 'portrait' else "Landscape"
    
    # Get related games (next 3 games in list, wrapping around)
    related_games_html = ""
    for j in range(1, 4):
        related_idx = (i + j) % len(games)
        related_game = games[related_idx]
        related_games_html += related_game_template.format(
            cover_image=related_game['cover_image'],
            name=related_game['name'],
            category=related_game['category'].replace('-', ' ').title(),
            description_short=related_game['description'][:100] + '...',
            slug=related_game['slug']
        )
    
    # Generate HTML content
    html_content = game_page_template.format(
        id=game['id'],
        name=game['name'],
        slug=game['slug'],
        description=game['description'],
        category=game['category'],
        category_display=category_display,
        category_slug=category_slug,
        orientation=game['orientation'],
        orientation_display=orientation_display,
        rating=game['rating'],
        rating_display=rating_display,
        rating_count=rating_count,
        stars=stars,
        plays_count=plays_count,
        width=game['width'],
        height=game['height'],
        cover_image=game['cover_image'],
        icon_image=game['icon_image'],
        embed_url=game['embed_url'],
        related_games=related_games_html
    )
    
    # Write to file
    filename = f"games/{game['slug']}.html"
    with open(filename, 'w') as f:
        f.write(html_content)
    
    print(f"Created: {filename}")

print(f"\nSuccessfully created {len(games)} game pages!")