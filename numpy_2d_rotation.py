import numpy as np
def rotate_point(x,y,angle_deg):
    theta = np.radians(angle_deg)
    rotation_matrix = np.array([[np.cos(theta), -np.sin(theta)],
                                [np.sin(theta), np.cos(theta)]])
    point = np.array([x, y])
    return rotation_matrix @ point
if __name__ == "__main__":
    px, py = 2.0, 0.0
    for angle in [0,45,90,180]:
        rx,ry=rotate_point(px,py,angle)
        print(f"Rotated {angle:3d}->({rx:5.2f}, {ry:5.2f})")