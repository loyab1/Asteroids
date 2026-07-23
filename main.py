import pygame
from constants import *
from logger import log_state



def RunningLog():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")

    print(f"Screen Width: {SCREEN_WIDTH}\nScreen Height: {SCREEN_HEIGHT}")

def main():
    pygame.init()
    #Initialize game window
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    RunningLog()


    while True:
        log_state()
        #Set background color of game window
        screen.fill("black")
        for event in pygame.event.get():
            #Close game window
            if event.type == pygame.QUIT:
                return
        #Updates the contents of the displaye   
        pygame.display.flip()

if __name__ == "__main__":
    main()
