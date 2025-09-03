import characters
from pgzero.builtins import Actor

class Hero(characters.Character):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.base_name = 'hero'
        self.actor = Actor('hero_idle0', center=(x, y))
        self.lives = 3
        self.invulnerable = 0
        
    def update(self, platforms):
        self.speed_y += 0.5
        self.check_platform_collisions(platforms)
        self.x += self.speed_x
        self.y += self.speed_y
        self.check_screen_bounds()
        self.actor.pos = (self.x, self.y)
        self.update_animation()
        
        if self.invulnerable > 0:
            self.invulnerable -= 1
            self.actor.opacity = 0.5 if int(self.invulnerable * 10) % 2 == 0 else 1.0
        else:
            self.actor.opacity = 1.0
    
    def hit(self):
        if self.invulnerable <= 0:
            self.lives -= 1
            self.invulnerable = 60
            if self.lives <= 0:
                self.alive = False

