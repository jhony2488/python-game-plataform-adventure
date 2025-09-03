TITLE_GAME = "Platform Adventure"
WIDTH_GAME = 800
HEIGHT_GAME = 600

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
PLATFORM_COLOR = (150, 75, 0)

def platformsList(Rect):
    platforms = [
    Rect(0, 550, 800, 20),
    Rect(50, 450, 120, 15),
    Rect(200, 380, 120, 15),
    Rect(50, 310, 120, 15),
    Rect(630, 450, 120, 15),
    Rect(480, 380, 120, 15),
    Rect(630, 310, 120, 15),
    Rect(340, 280, 120, 15),
    Rect(340, 180, 120, 15),
    Rect(200, 230, 80, 15),
    Rect(520, 230, 80, 15),
    Rect(340, 100, 120, 15),
    ]
    return platforms
def enemiesList(Enemy):
    enemies = [
    Enemy(200, 500, patrol_distance=150, behavior='patrol'),
    Enemy(600, 500, patrol_distance=150, behavior='patrol'),
    Enemy(340, 260, patrol_distance=100, behavior='chase'),
    Enemy(340, 80, patrol_distance=80, behavior='jump'),
    ]
    return enemies
