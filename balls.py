# we want to generate a number of balls and give them positions and speed in 2D, then update those every unit of time
# ignoring collision for now
import numpy as np
import pandas as pd

my_balls_speed = np.array()
my_balls_pos = np.array()

def ball_create():
    """Create a number of balls as requested"""

    n = int(input("How many balls to start?: "))
    print(f"number of balls to be generated: {n}")
    # creates a ball's velocity in 2D
    for i in n:
        velocity = [np.random.normal(Mean=5, Standard_Deviation=2, size=1), np.random.normal(Mean=5, Standard_Deviation=2, size=1)]
        # creates a ball's position in 2D
        position  = [np.random.normal(Mean=5, Standard_Deviation=2, size=1), np.random.normal(Mean=5, Standard_Deviation=2, size=1)]
        my_balls_speed.append(velocity)
        my_balls_pos.append(position)


ball_create()

