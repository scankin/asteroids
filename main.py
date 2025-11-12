import pygame 
from constants import *
from logger import log_state

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Starting game loop
    number = True
    while number:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        log_state()
        screen.fill('black')
        pygame.display.flip()
        delta_time = clock.tick(60)
        dt = delta_time / 1000 # Converting delta time to secs


if __name__ == "__main__":
    main()
