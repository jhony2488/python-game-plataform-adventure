def on_mouse_down_action(start_button, sound_button, exit_button, pos, music , sounds, MENU, PLAYING,game_state, sound_enabled ):

    if game_state == MENU:
        if start_button.collidepoint(pos):
            game_state = PLAYING
            if sound_enabled:
                try:
                    music.play('game_music')
                    music.set_volume(0.5)
                except:
                    pass
                try:
                    sounds.click.play()
                except:
                    pass
        elif sound_button.collidepoint(pos):
            sound_enabled = not sound_enabled
            if sound_enabled:
                try:
                    sounds.click.play()
                    music.unpause()
                    music.set_volume(0.5)
                except:
                    pass
            else:
                try:
                    music.pause()
                except:
                    pass
        elif exit_button.collidepoint(pos):
            quit()
        
    return game_state, sound_enabled
    
def on_key_down_action(key, sound_enabled, game_state, player, keys, sounds, PLAYING):
    if game_state == PLAYING and player.alive:
        if key == keys.SPACE and not player.is_jumping:
            player.speed_y = -12
            player.is_jumping = True
            if sound_enabled:
                sounds.jump.play()
    elif key == keys.SPACE:
        game_state = PLAYING

    return game_state, player

def update_action(game_state, player, keyboard, platforms, enemies, PLAYING):
    if game_state == PLAYING:
        if keyboard.left:
            player.speed_x = -5
            player.facing_right = False
        elif keyboard.right:
            player.speed_x = 5
            player.facing_right = True
        else:
            player.speed_x = 0
        player.update(platforms)
        for enemy in enemies:
            enemy.update(platforms, player)
        if player.lives <= 0:
            player.alive = False

    return game_state