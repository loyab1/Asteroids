import pygame
from constants import *


def RunningLog():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")

    print(f"Screen Width: {SCREEN_WIDTH}\nScreen Height: {SCREEN_HEIGHT}")

def main():
    RunningLog()

if __name__ == "__main__":
    main()
