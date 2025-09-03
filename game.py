import pgzrun
from pygame.rect import Rect
from pgzero.builtins import * 
from enemy import Enemy
from hero import Hero
from draw import draw_game, draw_menu
from actions import on_mouse_down_action, on_key_down_action,update_action
from constants import platformsList, enemiesList, WIDTH_GAME, HEIGHT_GAME,TITLE_GAME

TITLE = TITLE_GAME
WIDTH = WIDTH_GAME
HEIGHT = HEIGHT_GAME

MENU = 0
PLAYING = 1
game_state = MENU

start_button = Rect(300, 200, 200, 50)
sound_button = Rect(300, 300, 200, 50)
exit_button = Rect(300, 400, 200, 50)

sound_enabled = True

player = Hero(100, 500)

platforms = platformsList(Rect)
enemies = enemiesList(Enemy)

def update():
    global game_state
    game_state= update_action(game_state, player, keyboard, platforms, enemies, PLAYING)

def reset_game():
    global player, enemies
    player = Hero(100, 500)
    enemies = [
        Enemy(200, 500, patrol_distance=150, behavior='patrol'),
        Enemy(600, 500, patrol_distance=150, behavior='patrol'),
        Enemy(340, 260, patrol_distance=100, behavior='chase'),
        Enemy(340, 80, patrol_distance=80, behavior='jump'),
    ]
    if sound_enabled:
        try:
            music.play('game_music')
            music.set_volume(0.5)
        except:
            pass

def on_key_down(key):
    global game_state, player
    game_state, player = on_key_down_action(
        key, sound_enabled, game_state, player, keys, sounds, PLAYING
    )
    if key == keys.SPACE:
        if not player.alive:
            reset_game()

def on_mouse_down(pos):
   global game_state, sound_enabled
   game_state, sound_enabled = on_mouse_down_action(start_button, sound_button, exit_button, pos, music , sounds, MENU, PLAYING,game_state, sound_enabled)

def draw():
    screen.clear()
    if game_state == MENU:
        draw_menu(start_button, sound_button, exit_button, sound_enabled, screen)
    elif game_state == PLAYING:
        draw_game(platforms, enemies, player, screen)

pgzrun.go()
