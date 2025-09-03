

from constants import BLACK , WHITE, PLATFORM_COLOR
from pgzero.builtins import *
def draw_menu(start_button, sound_button, exit_button, sound_enabled, screen):
    screen.fill(BLACK)
    screen.draw.filled_rect(start_button, WHITE)
    screen.draw.filled_rect(sound_button, WHITE)
    screen.draw.filled_rect(exit_button, WHITE)
    screen.draw.text("Start Game", center=(400, 225), fontsize=32, color=BLACK)
    screen.draw.text("Sound: " + ("ON" if sound_enabled else "OFF"), center=(400, 325), fontsize=32, color=BLACK)
    screen.draw.text("Exit", center=(400, 425), fontsize=32, color=BLACK)

def draw_game(platforms, enemies, player, screen):
    screen.fill((135, 206, 235))
    for platform in platforms:
        shadow = Rect(platform.x + 2, platform.y + 2, platform.width, platform.height)
        screen.draw.filled_rect(shadow, (100, 50, 0))
        screen.draw.filled_rect(platform, PLATFORM_COLOR)
    
    for enemy in enemies:
        enemy.actor.draw()
    
    if player.alive:
        player.actor.draw()
        for i in range(player.lives):
            x, y = 30 + i * 30, 30
            screen.draw.filled_circle((x, y), 8, (255, 0, 0))
            screen.draw.filled_circle((x-4, y-4), 4, (255, 0, 0))
            screen.draw.filled_circle((x+4, y-4), 4, (255, 0, 0))
    else:
        screen.draw.text("Game Over!", center=(400, 300), fontsize=64, color=WHITE)
        screen.draw.text("Press SPACE to restart", center=(400, 370), fontsize=32, color=WHITE)

