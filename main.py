import pygame
import numpy as np
from robot import Robot
from controller import Controller

def main():

    blue = (0, 0, 255)
    red = (255, 0, 0)
    green = (0, 255, 0)
    # x, y, theta
    robot_pose = (400, 300, 0)
    # x, y
    target = (700, 400)
    length = 25
        
    pygame.init()

    bot = Robot(*robot_pose)

    controller = Controller(*target)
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
        v, w = 0, 0
        v, w = controller.motion(*bot.get_postion())

        bot.move(v, w, dt=dt)

        # robot
        pygame.draw.circle(
            screen,
            blue,
            (int(bot.x), int(600 - bot.y)),
            15
        )

        # robot direction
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

        # target
        pygame.draw.circle(
            screen,
            green,
            (target[0], 600 - target[1]),
            15
        )

        pygame.display.flip()


    pygame.quit()

if __name__ == "__main__":

    main()

    
