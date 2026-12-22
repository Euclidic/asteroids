import pygame # type: ignore
import sys
from shot import Shot
from circleshape import CircleShape
from asteroid import Asteroid
from asteroidfield import AsteroidField
from player import Player # type: ignore
from logger import log_state
from logger import log_event
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)

    shots = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable) # type: ignore
    AsteroidField.containers = (updatable,)

    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    
    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event('asteroid_shot')
                    asteroid.split()
                    shot.kill()
                if player.collides_with(asteroid):
                    log_event('player_hit')
                    print('Game over!')
                    sys.exit()
                else:
                    pass


        updatable.update(dt)
        screen.fill('black')
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()


        dt = clock.tick(60) / 1000


        
        

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f'Screen width: {SCREEN_WIDTH}')
    print(f'Screen height: {SCREEN_HEIGHT}')

if __name__ == "__main__":
    main()
