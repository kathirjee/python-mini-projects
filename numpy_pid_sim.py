import numpy as np
def simulate_pid(
        setpoint:float,
        kp:float,
        ki:float,
        kd:float,
        dt:float=0.1,
        steps:int=25,
)-> np.ndarray:
    value=0.0
    integral=0.0
    prev_error=0.0
    history=np.zeros(steps)
    for i in range(steps):
        error=setpoint-value
        integral+=error*dt
        derivative=(error-prev_error)/dt
        output=kp*error+ki*integral+kd*derivative
        value+=output*dt
        prev_error=error
        history[i]=value
    return history
if __name__=="__main__":
    trajectory=simulate_pid(setpoint=10.0,kp=2.2,ki=0.4,kd=0.1)
    print("Target:10.0")
    print("Trajectory:",np.round(trajectory,2))
    print(f"Final value:{trajectory[-1]:.2f}")