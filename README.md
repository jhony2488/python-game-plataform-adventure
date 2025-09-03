# Platform Adventure Game

Um jogo de plataforma simples criado com Python

## Requirements

- Python 3.6 or higher
- Pygame Zero (pgzero)

## Installation

1. Crie um ambiente virtual Python:
```bash
python -m venv venv
```

2. Ative o ambiente virtual:
- Windows:
```bash
.\venv\Scripts\activate
```
- Linux/Mac:
```bash
source venv/bin/activate
```

3. Instalar os packages necessários:
```bash
pip install -r requirements.txt
```

## Required Assets

O jogo precisa dos seguintes recursos de imagem na pasta `images`:
- hero_idle0.png, hero_idle1.png (idle animation)
- hero_walk0.png, hero_walk1.png (running animation)
- enemy_idle.png (idle animation)
- enemy_walk0.png, enemy_walk1.png (running animation)

Recursos sonoros na pasta `sounds`:
- jump.wav
- click.wav

Recursos musicais na pasta `music`:
- game_music.wav

## How to Play

1. Rodar o jogo:
```bash
python game.py
```

2. Controles do jogo:
- Seta para a esquerda: Mover para a esquerda
- Seta para a direita: Mover para a direita
- Espaço: Pular
