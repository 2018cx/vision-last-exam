import numpy as np


def matrix(camera, fx, offset=(0.0, 0.0)):
    u, v = np.asarray(camera["nominal_center_xy"]) + offset
    return np.array([[fx, 0, u], [0, fx * camera["aspect_fy_over_fx"], v], [0, 0, 1.0]])
