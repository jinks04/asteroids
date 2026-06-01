import pygame
import sys
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state
from logger import log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    #print("Starting Asteroids with pygame version: VERSION")
    #print(
    #    f"Screen width: {SCREEN_WIDTH}"
    #    f"Screen height: {SCREEN_HEIGHT}"
    #)

    #init pygame and variables
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0

    # groups    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # containers
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, drawable, updatable)

    #set start position player
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid = AsteroidField()


    # infinite loop
    while True:

        # loging to file
        log_state()

        # start game event queue
        for event in pygame.event.get():

            #close game if window closed
            if event.type == pygame.QUIT:
                return
            
        # game mechanics

        #groups
        #rotate and move player
        updatable.update(dt)

        # black screen 
        screen.fill("black")

        # draw player and later rest of things
        for dr in drawable:  
            dr.draw(screen)

        # refresh screen
        pygame.display.flip()

        for ast in asteroids:
            if ast.collides_with(player) == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        

        for ast in asteroids:
            for shot in shots:
                if ast.collides_with(shot):
                    log_event("asteroid_shot")
                    ast.split()
                    shot.kill()

        # limt framerate
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
