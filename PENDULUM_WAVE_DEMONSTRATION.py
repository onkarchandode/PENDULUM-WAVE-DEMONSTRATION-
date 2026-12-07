
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Number of pendulums
N = 10

# Pendulum lengths
lengths = np.linspace(1.0, 1.5, N)

# Gravity
g = 9.81

# Initial angle
A = np.radians(25)

# Time
t = np.linspace(0, 30, 1000)

# 3D figure
fig = plt.figure(figsize=(9, 7))
ax = fig.add_subplot(111, projection='3d')

ax.set_xlim(-2, 2)
ax.set_ylim(-2, 2)
ax.set_zlim(-1.8, 0.5)

ax.set_title("3D Pendulum Wave Demonstration")
ax.set_xlabel("X Axis")
ax.set_ylabel("Y Axis")
ax.set_zlabel("Z Axis")

# Support points
lines = []
balls = []

for i in range(N):
    line, = ax.plot([], [], [], linewidth=2)
    ball, = ax.plot([], [], [], 'o', markersize=8)
    lines.append(line)
    balls.append(ball)

def update(frame):

    time = frame * 0.04

    for i in range(N):

        L = lengths[i]

        # Pendulum motion
        omega = np.sqrt(g / L)
        theta = A * np.cos(omega * time)

        # 3D position
        x = L * np.sin(theta)
        y = 0
        z = -L * np.cos(theta)

        # Update string
        lines[i].set_data([0, x], [0, y])
        lines[i].set_3d_properties([0, z])

        # Update bob
        balls[i].set_data([x], [y])
        balls[i].set_3d_properties([z])

    return lines + balls

ani = FuncAnimation(
    fig,
    update,
    frames=750,
    interval=40,
    blit=False
)

plt.show()
