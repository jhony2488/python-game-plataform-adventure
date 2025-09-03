from pygame.rect import Rect
from constants import WIDTH_GAME, HEIGHT_GAME

class Character:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.speed_x = 0
        self.speed_y = 0
        self.frame = 0
        self.facing_right = True
        self.is_jumping = False
        self.alive = True
        
    def update_animation(self):
        if self.base_name == 'hero':
            if self.speed_x == 0:
                self.frame = (self.frame + 0.1) % 2
                self.actor.image = f'{self.base_name}_idle{int(self.frame)}'
            else:
                if self.facing_right:
                    self.actor.image = 'hero_walk1'
                else:
                    self.actor.image = 'hero_walk0'
        else:
            if self.speed_x == 0:
                self.actor.image = f'{self.base_name}_idle'
            else:
                if self.facing_right:
                    self.actor.image = f'{self.base_name}_walk0'
                else:
                    self.actor.image = f'{self.base_name}_walk1'
        
    def check_platform_collisions(self, platforms):
        new_x = self.x + self.speed_x
        new_y = self.y + self.speed_y
        
        char_rect = Rect(new_x-20, new_y-25, 40, 50)
        
        for platform in platforms:
            if char_rect.colliderect(platform):
                if self.speed_y > 0:
                    char_rect.bottom = platform.top
                    self.y = char_rect.centery
                    self.speed_y = 0
                    self.is_jumping = False
                elif self.speed_y < 0:
                    char_rect.top = platform.bottom
                    self.y = char_rect.centery
                    self.speed_y = 0
                return True
        return False
        
    def check_screen_bounds(self):
        if self.x < 20:
            self.x = 20
            self.speed_x = 0
        elif self.x > WIDTH_GAME - 20:
            self.x = WIDTH_GAME - 20
            self.speed_x = 0
            
        if self.y < 25:
            self.y = 25
            self.speed_y = 0
        elif self.y > HEIGHT_GAME:
            self.y = HEIGHT_GAME - 25
            self.speed_y = 0
            self.is_jumping = False
