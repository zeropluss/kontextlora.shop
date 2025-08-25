#!/usr/bin/env python3
import json

# Read existing selected games
with open('selected_games.json', 'r') as f:
    selected_games = json.load(f)

# Add one more game manually to reach 30 games
new_game = {
    "id": "CIT64",
    "name": "Hidden Among Thieves",
    "slug": "hidden-among-thieves",
    "description": "Navigate a world of stealth and strategy in Hidden Among Thieves. Choose your path wisely as you gather loot, with every choice shaping your fate. Explore hidden chambers, outsmart rivals, and unveil secrets to reign supreme in this thrilling arcade adventure.",
    "category": "retro",
    "orientation": "portrait",
    "rating": 0.32432432,
    "width": 600,
    "height": 800,
    "cover_image": "https://img.gamepix.com/games/hidden-among-thieves/cover/hidden-among-thieves.png?w=320",
    "icon_image": "https://img.gamepix.com/games/hidden-among-thieves/icon/hidden-among-thieves.png?w=105",
    "embed_url": "https://play.gamepix.com/hidden-among-thieves/embed?sid=1"
}

# Check if this game ID is already in the list
existing_ids = {game['id'] for game in selected_games}
if new_game['id'] not in existing_ids:
    selected_games.append(new_game)
    print(f"Added game: {new_game['name']} (ID: {new_game['id']})")
else:
    print(f"Game {new_game['id']} already exists, trying another...")

# Save updated games list
with open('selected_games.json', 'w') as f:
    json.dump(selected_games, f, indent=2)

print(f"Now have {len(selected_games)} games selected.")