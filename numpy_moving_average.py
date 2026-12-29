import numpy as np
def moving_average_1d(signal:np.ndarray, window:int) -> np.ndarray:
    if window <= 0 or window > signal.size:
        raise ValueError("window must be between 1 and len(signal)")
    kernel=np.ones(window,dtype=float)/window
    return np.convolve(signal,kernel,mode='valid')
if __name__=="__main__":
    speed_rpm=np.array([1480.0,1525.0,1495.0,1540.0,1505.0,1490.0,1515.0,1500.0])
    smoothed=moving_average_1d(speed_rpm,3)
    print("Raw RPM:",speed_rpm)
    print("Smoothed (3)",np.round(smoothed,2))