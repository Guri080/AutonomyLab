import numpy as np


def motion(x, y, theta, target_x, target_y, k = 4, k_v = 10):
    disp_x = target_x - x
    disp_y = target_y - y

    target_theta = np.arctan2(disp_y, disp_x)
    target_dist = np.sqrt(disp_x**2 + disp_y**2)

    error_theta = target_theta - theta

    error_theta = (error_theta + np.pi) % (2 * np.pi) - np.pi

    if abs(error_theta) > np.deg2rad(5):
        angular_vel = k * error_theta
        v = 0
    else:
      angular_vel = 0
      v = min(50, k_v * target_dist)

    if target_dist <= 1:
        return 0, 0

    return v, angular_vel 