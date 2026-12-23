import pygame
# we want to generate a number of balls and give them positions and speed in 2D, then update those every unit of time
# ignoring ball collision for now
# ignore acceleration
import numpy as np

# setup pygame
pygame.init()
screen = pygame.display.set_mode((1300, 1300))


def ball_create():
    """Create a number of balls as requested"""

    # n = int(input("How many balls to start?: "))
    n = 80
    print(f"number of balls to be generated: {n}")
    # creates a ball's velocity in 2D
    my_balls_speed_list = []
    my_balls_pos_list = []
    ball_colour = []
    for i in range(n):
        # spawn in my balls, centrally on the screen
        velocity = [np.random.normal(0,5),
                    np.random.normal(0,5)]
        # creates a ball's position in 2D
        position  = [np.random.normal(screen.get_width() / 2, screen.get_width() / 10),
                     np.random.normal(screen.get_height() / 2, screen.get_height() / 10)]
        col = "blue"
        ball_colour.append(col)
        my_balls_speed_list.append(velocity)
        my_balls_pos_list.append(position)

    return my_balls_speed_list, my_balls_pos_list, ball_colour

ball_speed, ball_pos, ball_col = ball_create()


def update_my_balls():
    """Update the velocity and position of my balls"""

    # using suvat for the updates
    # and solves the collision with the screen walls
    x = 0
    for pos in ball_pos:
        # updates the speeds of the balls
        pos[0] += ball_speed[x][0] * 1
        pos[1] += (ball_speed[x][1] * 1)

        # handles colliding with a screen edge
        if pos[0]+10 >= screen.get_width() or pos[0]-10 <= 0:
            ball_speed[x][0] *= -1
            # corrects position if colliding a screen edge
            if pos[0]+10 > screen.get_width():
                pos[0] = screen.get_width() - 10
            if pos[0]-10 < 0:
                pos[0] = 10

        if pos[1]+10 > screen.get_height() or pos[1]-10 < 0:
            ball_speed[x][1] *= -1
            if pos[1]+10 > screen.get_height():
                pos[1] = screen.get_height() - 10
            if pos[1]-10 < 0:
                pos[1] = 10
        x = x + 1
    # checking ball collision

    # if all the balls are the same colour start the initial infection
        if set(ball_col) == {"red"}:
            ball_col[0] = "blue"

        if ball_col[0] == "blue":
            # spread infection
            for i, pos1 in enumerate(ball_pos):
                for j, pos2 in enumerate(ball_pos):
                    if i != j and abs(pos2[0] - pos1[0]) < 20 and abs(pos2[1] - pos1[1]) < 20:
                        if ball_col[i] == "blue" or ball_col[j] == "blue":
                            ball_col[i] = "blue"
                            ball_col[j] = "blue"
                        


    # infection reversal
        if set(ball_col) == {"blue"}:
            ball_col[0] = "red"

        if ball_col[0] == "red":
            # spread infection
            for i, pos1 in enumerate(ball_pos):
                for j, pos2 in enumerate(ball_pos):
                    if i != j and abs(pos2[0] - pos1[0]) < 20 and abs(pos2[1] - pos1[1]) < 20:
                        if ball_col[i] == "red" or ball_col[j] == "red":
                            ball_col[i] = "red"
                            ball_col[j] = "red"

        

    # show my balls in screen
    x = 0
    for pos in ball_pos:
        pygame.draw.circle(screen, ball_col[x], pos, 10)
        x+=1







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

