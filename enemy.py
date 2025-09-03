import characters
from pgzero.builtins import Actor
from constants import WIDTH_GAME

class Enemy(characters.Character):
    def __init__(self, x, y, patrol_distance=100, behavior='patrol'):
        super().__init__(x, y)
        self.base_name = 'enemy'
        self.actor = Actor('enemy_walk0', center=(x, y))
        self.patrol_left = x - patrol_distance
        self.patrol_right = x + patrol_distance
        self.direction = 1
        self.behavior = behavior
        self.attack_timer = 0
        self.speed = 2
        self.walk_frames = 2
        
    def update(self, platforms, hero):
        if self.behavior == 'patrol':
            self.speed_x = self.direction * self.speed
            
            if self.x > min(self.patrol_right, WIDTH_GAME - 20):
                self.direction = -1
                self.facing_right = False
            elif self.x < max(self.patrol_left, 20):
                self.direction = 1
                self.facing_right = True
                
        elif self.behavior == 'chase':
            dx = hero.x - self.x
            distance = abs(dx)
            
            if distance < 250:
                self.direction = 1 if dx > 0 else -1
                self.speed_x = self.direction * self.speed
                self.facing_right = dx > 0
            else:
                self.speed_x = 0
                
        elif self.behavior == 'jump':
            self.speed_x = self.direction * self.speed
            
            if self.x > self.patrol_right:
                self.direction = -1
                self.facing_right = False
            elif self.x < self.patrol_left:
                self.direction = 1
                self.facing_right = True
            
            if not self.is_jumping and self.attack_timer <= 0:
                self.speed_y = -15
                self.is_jumping = True
                self.attack_timer = 120
                
            if self.attack_timer > 0:
                self.attack_timer -= 1
        
        self.speed_y += 0.5
        
        self.check_platform_collisions(platforms)
        
        self.x += self.speed_x
        self.y += self.speed_y
        
        self.check_screen_bounds()
        
        self.actor.pos = (self.x, self.y)
        
        self.update_animation()
        
        if self.actor.colliderect(hero.actor) and hero.alive and hero.invulnerable <= 0:
            hero.hit()
