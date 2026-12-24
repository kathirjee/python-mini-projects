import numpy as np
readings=np.array([120.4, 119.8, 121.1, 120.0, 120.7, 135.2, 119.5])
print("Raw readings:",readings)
print(f"Mean:{np.mean(readings):.2f}cm")
print(f"Median:{np.median(readings):.2f}cm")
print(f"Std dev:{np.std(readings):.2f}cm")
median=np.median(readings)
filtered=readings[np.abs(readings-median)<5.0]
print("Filtered readings", filtered)
print(f"Clean Mean:{np.mean(filtered):.2f}cm")