import numpy as np
def kalman_filter_1d(
        measurements:np.ndarray,
        dt:float=0.1,
        process_var:float=0.05,
        measurement_var:float=0.8,
)->np.ndarray:
    estimate=measurements[0]
    error_cov=1.0
    estimates=np.zeros_like(measurements,dtype=float)
    for i,z in enumerate(measurements):
        pred_estimate=estimate
        pred_cov=error_cov+process_var
        kalman_gain=pred_cov/(pred_cov+measurement_var)
        estimate=pred_estimate+kalman_gain*(z-pred_estimate)
        error_cov=(1.0-kalman_gain)*pred_cov
        estimates[i]=estimate
    return estimates
if __name__=="__main__":
    rng=np.random.default_rng(42)
    true_pos=np.full(20,5.0)
    noisy_readings=true_pos+rng.normal(0.0,0.9,size=20)
    filtered=kalman_filter_1d(noisy_readings)
    print("Noisy:",np.round(noisy_readings,2))
    print("Filtered:",np.round(filtered,2))
    print(f"Final estimate:{filtered[-1]:.2f}")
