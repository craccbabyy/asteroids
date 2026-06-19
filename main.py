import pygame
from constants import * # (rn only SCREEN_HEIGHT and SCREEN_WIDTH)
from logger import log_state

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # INITIALIZE AND GET A NEW GUI WINDOW INSTANCE
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    while True:
        log_state()
        
        # start processing the pygame event queue
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        # refresh window - CALL THIS LAST
        pygame.display.flip()

if __name__ == "__main__":
    main()





