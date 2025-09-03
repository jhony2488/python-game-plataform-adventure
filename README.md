# Platform Adventure Game

A simple platformer game created with Pygame Zero.

## Requirements

- Python 3.6 or higher
- Pygame Zero (pgzero)

## Installation

1. Create a Python virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
- Windows:
```bash
.\venv\Scripts\activate
```
- Linux/Mac:
```bash
source venv/bin/activate
```

3. Install required packages:
```bash
pip install -r requirements.txt
```

## Required Assets

The game needs the following image assets in the `images` folder:
- hero_idle0.png, hero_idle1.png (idle animation)
- hero_walk0.png, hero_walk1.png (running animation)
- enemy_idle.png (idle animation)
- enemy_walk0.png, enemy_walk1.png (running animation)

Sound assets in the `sounds` folder:
- jump.wav
- click.wav

Music assets in the `music` folder:
- game_music.wav

## How to Play

1. Run the game:
```bash
python game.py
```

2. Controls:
- Left Arrow: Move left
- Right Arrow: Move right
- Space: Jump

3. Features:
- Main menu with start, sound toggle, and exit options
- Animated hero character
- Patrolling enemies
- Platform jumping mechanics
- Background music and sound effects
