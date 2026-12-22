# we want to generate a number of balls and give them positions and speed in 2D, then update those every unit of time
# ignoring collision for now
import numpy as np
import pandas as pd


def ball_create():
    """Create a number of balls as requested"""

    n = int(input("How many balls to start?: "))
    print(f"number of balls to be generated: {n}")
    # creates a ball's velocity in 2D
    my_balls_speed_list = []
    my_balls_pos_list = []
    for i in range(n):
        velocity = [np.random.normal(5, 2, 1), np.random.normal(5, 2, 1)]
        # creates a ball's position in 2D
        position  = [np.random.normal(5, 2, 1), np.random.normal(5, 2, 1)]
        my_balls_speed_list.append(velocity)
        my_balls_pos_list.append(position)

    my_balls_speed = np.array(my_balls_speed_list)
    my_balls_pos = np.array(my_balls_pos_list)
    return my_balls_speed, my_balls_pos

ball_speed, ball_pos = ball_create()

