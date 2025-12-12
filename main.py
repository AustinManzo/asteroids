import pygame
from constants import *
from logger import log_state

version = pygame.version.ver


pygame.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

state = True
while state == True:
    
    log_state()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            state = False
        
    screen.fill("black")

    pygame.display.flip()



def main():
    print(f"Starting Asteroids with pygame version: {version}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()
