import numpy as np

class Robot():
    def __init__(self, x=0, y=0, theta=0):
        self.x = x
        self.y = y
        self.theta = theta

    def move(self, v, w, dt):
        self.x = self.x + v * np.cos(self.theta) * dt
        self.y = self.y + v * np.sin(self.theta) * dt
        self.theta = self.theta + w * dt

        self.theta = (self.theta + np.pi) % (2 * np.pi) - np.pi

    def get_postion(self):
        return self.x, self.y, self.theta

    def reset(self):
        self.x = 0
        self.y = 0
        self.theta = 0