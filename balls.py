import pygame
# we want to generate a number of balls and give them positions and speed in 2D, then update those every unit of time
# ignoring ball collision for now
# ignore acceleration
import numpy as np

# setup pygame
pygame.init()
screen = pygame.display.set_mode((1000, 1000))


def ball_create():
    """Create a number of balls as requested"""

    n = int(input("How many balls to start?: "))
    print(f"number of balls to be generated: {n}")
    # creates a ball's velocity in 2D
    my_balls_speed_list = []
    my_balls_pos_list = []
    for i in range(n):
        # spawn in my balls, centrally on the screen
        velocity = [np.random.normal(5,2),
                    np.random.normal(5,2)]
        # creates a ball's position in 2D
        position  = [np.random.normal(screen.get_width() / 2, screen.get_width() / 4),
                     np.random.normal(screen.get_width() / 2, screen.get_width() / 4)]
        my_balls_speed_list.append(velocity)
        my_balls_pos_list.append(position)

    return my_balls_speed_list, my_balls_pos_list

ball_speed, ball_pos = ball_create()


def update_my_balls():
    """Update the velocity and position of my balls"""

    # using suvat for the updates
    for pos in ball_pos:
        x = 0
        pos[0] += ball_speed[x][0] * dt
        pos[1] += ball_speed[x][0] * dt
        x += 1
    # show my balls in screen
    for pos in ball_pos:
        pygame.draw.circle(screen, (255, 255, 255), pos, 50)




clock = pygame.time.Clock()
running = True
# starting time
dt = 0

player_position = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)

while running:
    # option for quitting the game
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # refresh screen
    screen.fill((0, 0, 0))

    # draws my balls in motion
    update_my_balls()

    # display ball onscreen
    pygame.display.flip()

    dt = clock.tick(60) / 1000

pygame.quit()
