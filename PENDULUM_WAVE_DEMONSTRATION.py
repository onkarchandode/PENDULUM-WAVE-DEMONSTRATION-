import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button, Slider, RadioButtons

# ==========================================
# ADVANCED PHYSICS WAVE SIMULATION
# ==========================================

g = 9.81
N = 10
A = np.radians(25)

lengths = np.linspace(0.8, 1.2, N)
time = 0
speed = 1.0
running = True
mode = "Pendulum Wave"

# ==========================================
# FIGURE
# ==========================================

fig = plt.figure(figsize=(13, 8))
fig.subplots_adjust(left=0.08, right=0.76, bottom=0.22)

ax = fig.add_subplot(111, projection="3d")

ax.set_title("ADVANCED PHYSICS WAVE SIMULATION",
             fontsize=15, fontweight="bold")

ax.set_xlim(-3, 3)
ax.set_ylim(-2, 2)
ax.set_zlim(-1.8, 1.5)

ax.set_xlabel("X Axis")
ax.set_ylabel("Y Axis")
ax.set_zlabel("Z Axis")

ax.view_init(elev=22, azim=-60)

# ==========================================
# PENDULUM OBJECTS
# ==========================================

strings = []
balls = []

for i in range(N):
    line, = ax.plot([], [], [], linewidth=2)
    ball, = ax.plot([], [], [], "o", markersize=9)

    strings.append(line)
    balls.append(ball)

ax.plot([-3, 3], [0, 0], [0, 0], linewidth=5)

# ==========================================
# WAVE OBJECTS
# ==========================================

x = np.linspace(-3, 3, 100)

wave_line, = ax.plot([], [], [], linewidth=3)

particles, = ax.plot([], [], [], "o", markersize=6)

# Wave direction arrow
arrow = None

# ==========================================
# EXPLANATION PANEL
# ==========================================

info = fig.text(
    0.78, 0.72, "",
    fontsize=10,
    verticalalignment="top"
)

# ==========================================
# TRANSVERSE WAVE
# ==========================================

def transverse_wave():

    y = 0.7 * np.sin(2 * np.pi * (x / 3 - time))

    z = np.zeros_like(x)

    wave_line.set_data(x, y)
    wave_line.set_3d_properties(z)

    px = np.linspace(-3, 3, 15)

    py = 0.7 * np.sin(2 * np.pi * (px / 3 - time))

    particles.set_data(px, py)
    particles.set_3d_properties(np.zeros_like(px))

    ax.set_xlim(-3.5, 3.5)
    ax.set_ylim(-1.5, 1.5)
    ax.set_zlim(-1, 1)

    info.set_text(
        "TRANSVERSE WAVE\n\n"
        "Particle Motion:\n"
        "Up and Down\n\n"
        "Wave Direction:\n"
        "Horizontal (Right)\n\n"
        "Important Points:\n"
        "1. Crest\n"
        "2. Trough\n\n"
        "Definition:\n"
        "Particles vibrate perpendicular\n"
        "to wave propagation."
    )

# ==========================================
# LONGITUDINAL WAVE
# ==========================================

def longitudinal_wave():

    px = np.linspace(-3, 3, 45)

    displacement = 0.35 * np.sin(
        2 * np.pi * (px / 3 - time)
    )

    py = np.zeros_like(px)
    pz = np.zeros_like(px)

    # Particles move parallel to wave direction
    new_x = px + displacement

    particles.set_data(new_x, py)
    particles.set_3d_properties(pz)

    # Center reference line
    wave_line.set_data(x, np.zeros_like(x))
    wave_line.set_3d_properties(np.zeros_like(x))

    ax.set_xlim(-3.5, 3.5)
    ax.set_ylim(-1.5, 1.5)
    ax.set_zlim(-1, 1)

    info.set_text(
        "LONGITUDINAL WAVE\n\n"
        "Particle Motion:\n"
        "Forward and Backward\n\n"
        "Wave Direction:\n"
        "Horizontal (Right)\n\n"
        "Important Regions:\n"
        "1. Compression\n"
        "2. Rarefaction\n\n"
        "Definition:\n"
        "Particles vibrate parallel\n"
        "to wave propagation."
    )

# ==========================================
# PENDULUM WAVE
# ==========================================

def pendulum_wave():

    for i in range(N):

        L = lengths[i]

        omega = np.sqrt(g / L)

        theta = A * np.cos(omega * time)

        x0 = -2.5 + i * 5 / (N - 1)

        px = x0
        py = L * np.sin(theta)
        pz = -L * np.cos(theta)

        strings[i].set_data(
            [x0, px],
            [0, py]
        )

        strings[i].set_3d_properties([0, pz])

        balls[i].set_data([px], [py])
        balls[i].set_3d_properties([pz])

    wave_line.set_data([], [])
    wave_line.set_3d_properties([])

    particles.set_data([], [])
    particles.set_3d_properties([])

    ax.set_xlim(-3.5, 3.5)
    ax.set_ylim(-2, 2)
    ax.set_zlim(-1.8, 1.5)

    info.set_text(
        "PENDULUM WAVE\n\n"
        "Total Pendulums: 10\n\n"
        "Different Lengths:\n"
        "Different Frequencies\n\n"
        "Motion:\n"
        "Oscillatory Motion\n\n"
        "Observation:\n"
        "Wave-like Patterns\n"
        "are formed."
    )

# ==========================================
# UPDATE FUNCTION
# ==========================================

def update(frame):

    global time

    if running:
        time += 0.025 * speed

    for item in strings + balls:
        item.set_visible(mode == "Pendulum Wave")

    wave_line.set_visible(mode != "Pendulum Wave")
    particles.set_visible(mode != "Pendulum Wave")

    if mode == "Pendulum Wave":
        pendulum_wave()

    elif mode == "Transverse Wave":
        transverse_wave()

    elif mode == "Longitudinal Wave":
        longitudinal_wave()

    return strings + balls + [wave_line, particles]

# ==========================================
# CONTROL FUNCTIONS
# ==========================================

def pause(event):

    global running
    running = not running

    pause_button.label.set_text(
        "Resume" if not running else "Pause"
    )


def reset(event):

    global time
    time = 0


def change_speed(value):

    global speed
    speed = value


def change_mode(label):

    global mode
    mode = label

    for item in strings + balls:
        item.set_visible(mode == "Pendulum Wave")

# ==========================================
# BUTTONS
# ==========================================

ax_pause = plt.axes([0.10, 0.10, 0.12, 0.06])
pause_button = Button(ax_pause, "Pause")
pause_button.on_clicked(pause)

ax_reset = plt.axes([0.25, 0.10, 0.12, 0.06])
reset_button = Button(ax_reset, "Reset")
reset_button.on_clicked(reset)

ax_speed = plt.axes([0.43, 0.11, 0.25, 0.04])

speed_slider = Slider(
    ax_speed,
    "Speed",
    0.2,
    3.0,
    valinit=1.0
)

speed_slider.on_changed(change_speed)

# ==========================================
# MODE SELECTION
# ==========================================

ax_mode = plt.axes([0.79, 0.30, 0.18, 0.20])

radio = RadioButtons(
    ax_mode,
    (
        "Pendulum Wave",
        "Transverse Wave",
        "Longitudinal Wave"
    )
)

radio.on_clicked(change_mode)

# ==========================================
# RUN SIMULATION
# ==========================================

ani = FuncAnimation(
    fig,
    update,
    interval=40,
    cache_frame_data=False
)

plt.show()