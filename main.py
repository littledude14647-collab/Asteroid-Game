import pygame # type: ignore
from constants import *
from player import *
from circleshape import *
from asteroidfield import *
import sys
from shot import *
def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    #groups
    updateable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    #containers
    Player.containers = (updateable, drawable)
    Asteroid.containers = (updateable, drawable, asteroids)
    AsteroidField.containers = (updateable)
    Shot.containers = (shots, updateable, drawable)
    player = Player((SCREEN_WIDTH/2), (SCREEN_HEIGHT/2))
    asteroidfield = AsteroidField()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    #start of game loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0, 0, 0))
        # update
        updateable.update(dt)
        for thing in asteroids:
            if player.collision(thing) == True:
                print("Game over!")
                sys.exit()
        for thing in asteroids:
            for something in shots:
                if thing.collision(something) == True:
                    thing.split()
                    something.kill()
        # draw
        for thing in drawable:
            thing.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000
        



if __name__ == "__main__":
    main()
