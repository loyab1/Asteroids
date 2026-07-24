import pygame
from constants import *
from logger import log_state
from player import *


def RunningLog():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")

    print(f"Screen Width: {SCREEN_WIDTH}\nScreen Height: {SCREEN_HEIGHT}")

    

def main():
    pygame.init()
    #Delta Time varaible and clock object to keep track of time
    dt: float  = 0.0
    frameclock = pygame.time.Clock()
    #Initialize game window
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    RunningLog()
    

    while True:
        log_state()
        #Set background color of game window
        screen.fill("black")
        for event in pygame.event.get():
            #Close game window
            if event.type == pygame.QUIT:
                return
        player.draw(screen)
        player.update(dt)
        
        #Updates the contents of the display   
        pygame.display.flip()


        #Tick 60 frames a second
        #Called at the end of the game loop. divided by miliseconds
        dt = frameclock.tick(60) / 1000

    

if __name__ == "__main__":
    main()
