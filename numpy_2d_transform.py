import numpy as np
def make_transform_2d(x: float, y: float, angle_deg:float)->np.ndarray:
    theta = np.radians(angle_deg)
    c,s=np.cos(theta),np.sin(theta)
    return np.array([[c,-s,x],[s,c,y],[0.0,0.0,1.0],])
def apply_transform(transform: np.ndarray, points_xy:np.ndarray)->np.ndarray:
    ones=np.ones((points_xy.shape[0],1))
    homogeneous=np.hstack([points_xy,ones])
    transformed=(transform @ homogeneous.T).T
    return transformed[:,:2]
if __name__=="__main__":
    robot_to_world=make_transform_2d(1.5,-0.5,90.0)
    detections=np.array([[2.0,0.0],[0.0,1.0],])
    world_detections=apply_transform(robot_to_world,detections)
    print("World coordinates:\n",np.round(world_detections,2))