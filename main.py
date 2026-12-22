import pygame
import numpy as np
from robot import Robot

def main():

    blue = (0, 0, 255)
    red = (255, 0, 0)
    length = 25
        
    pygame.init()

    bot = Robot(x = 400,
                y = 300,
                theta= 0)
    clock = pygame.time.Clock()

    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Autonomous Navigation")

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((255, 255, 255))

        dt = clock.tick(60) / 1000.0

        keys = pygame.key.get_pressed()

        v, w = 5, 5
        if keys[pygame.K_UP]:
            v = 100
        if keys[pygame.K_DOWN]:
            v = -100
        if keys[pygame.K_LEFT]:
            w = 1
        if keys[pygame.K_RIGHT]:
            w = -1

        bot.move(v, w, dt=dt)

        pygame.draw.circle(
            screen,
            blue,
            (int(bot.x), int(600 - bot.y)),
            15
        )

        pygame.draw.line(
            screen,
            red,
            (int(bot.x), int(600 - bot.y)),
            (
                int(bot.x + length * np.cos(bot.theta)),
                int(600 - (bot.y + length * np.sin(bot.theta)))
            ),
            3
        )
        pygame.display.flip()


    pygame.quit()

if __name__ == "__main__":

    main()

    
