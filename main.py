import pygame
import numpy as np
from robot import Robot
from controller import motion as controllerMotion
from planner import astar


def check_collision(x, y, radius, rect):
    rect_x, rect_y, width, height = rect

    closest_x = np.clip(x, rect_x, rect_x + width)
    closest_y = np.clip(y, rect_y, rect_y + height)

    distance_squared = (x - closest_x)**2 + (y - closest_y)**2

    return distance_squared <= radius**2


def main():

    blue = (0, 0, 255)
    red = (255, 0, 0)
    green = (0, 255, 0)
    yellow = (0, 255, 255)
    pink = (255, 192, 203)
    # x, y, theta
    robot_pose = (400, 100, 0)
    robot_radius = 15
    # x, y
    target = (700, 400)
    # x, y, width, height
    rect_obs = (500, 250, 75, 300)
    length = 25

    grid_spacing = 10
        
    pygame.init()

    bot = Robot(*robot_pose)

    clock = pygame.time.Clock()

    screen = pygame.display.set_mode((800,600))
    pygame.display.set_caption("Autonomous Navigation")

    running = True

    # discretize the grid
    width, height = screen.get_size()
    nodes = set()

    for x in range(0, width, grid_spacing):
        for y in range(0, height, grid_spacing):

            if not (
                robot_radius <= x <= width - robot_radius
                and robot_radius <= y <= height - robot_radius
            ):
                continue

            if not check_collision(x, y, robot_radius, rect_obs):
                nodes.add((x, y))

    path = astar((robot_pose[0], robot_pose[1]), target, nodes, grid_spacing)

    waypoint_idx = 1
    tolerance = 1

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((255, 255, 255))

        # nodes
        for x, y in nodes:
            pygame.draw.circle(
                screen,
                pink,
                (x, height - y),
                1
            )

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
            robot_radius
        )

        # obstacle
        pygame.draw.rect(
        screen,
        yellow,
        (rect_obs[0], 600 - rect_obs[1] - rect_obs[3], rect_obs[2], rect_obs[3]))


        if path and len(path) > 1:
            pygame.draw.lines(
                screen,
                blue,
                False,
                [(x, height - y) for x, y in path],
                3
            )


        dt = clock.tick(60) / 1000.0
        v, w = 0, 0

        if path and waypoint_idx < len(path):

            target_x, target_y = path[waypoint_idx]

            distance = np.hypot(
                target_x - bot.x,
                target_y - bot.y
            )

            if distance <= tolerance:
                waypoint_idx += 1
            else:
                v, w = controllerMotion(
                    *bot.get_postion(),
                    target_x,
                    target_y
                )

        old_pose = bot.get_postion()

        bot.move(v, w, dt=dt)

        if check_collision(bot.x, bot.y, robot_radius, rect_obs):
            bot.x, bot.y, bot.theta = old_pose

            pygame.draw.circle(
                screen,
                red,
                (int(bot.x), int(600 - bot.y)),
                15
            )

        pygame.display.flip()


    pygame.quit()

if __name__ == "__main__":

    main()

    
