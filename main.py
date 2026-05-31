import numpy as np
import matplotlib.pyplot as plt

# --- PID Parameters (tune these) ---
Kp = 0.3
Ki = 0.05
Kd = 0.01

# --- Simulation Settings ---
target_speed = 100      # RPM we want to reach
dt = 0.01               # time step (seconds)
time = np.arange(0, 5, dt)  # simulate for 5 seconds

# --- Variables ---
speed = 0               # current motor speed
integral = 0
prev_error = 0
speeds = []             # to store speed at each step

# --- PID Loop ---
for t in time:
    error = target_speed - speed

    # PID calculations
    integral += error * dt
    derivative = (error - prev_error) / dt
    output = Kp * error + Ki * integral + Kd * derivative

    # Simulate motor response (simple model)
    speed += output * dt * 10   # scaling factor
    speed = min(speed, 150)     # cap max speed

    prev_error = error
    speeds.append(speed)

# --- Plot Results ---
plt.figure(figsize=(10, 5))
plt.plot(time, speeds, label='Motor Speed', color='blue')
plt.axhline(y=target_speed, color='red', linestyle='--', label='Target Speed')
plt.title('PID Controller - DC Motor Speed Control')
plt.xlabel('Time (seconds)')
plt.ylabel('Speed (RPM)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()