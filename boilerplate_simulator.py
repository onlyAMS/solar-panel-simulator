
import tkinter as tk
import serial
import math

# -----------------------------
# SERIAL CONFIGURATION
# -----------------------------

PORT = "COM5"
BAUD_RATE = 9600

try:
    arduino = serial.Serial(PORT, BAUD_RATE, timeout=0)
    print("Arduino connected!")
except serial.SerialException:
    arduino = None
    print("Arduino not connected. Check your COM port.")

# -----------------------------
# PANEL CONFIGURATION
# -----------------------------

panel_angle = 0
MIN_ANGLE = -60
MAX_ANGLE = 60

MOVEMENT_SPEED = 1.5
DEAD_ZONE = 0.08

left_value = 0
right_value = 0

# -----------------------------
# GUI
# -----------------------------

root = tk.Tk()
root.title("Solar Tracker Simulation")
root.geometry("800x550")
root.configure(bg="#18212f")

canvas = tk.Canvas(
    root,
    width=780,
    height=400,
    bg="#263548",
    highlightthickness=0
)

canvas.pack(pady=10)

status = tk.Label(
    root,
    text="Waiting for sensor data...",
    font=("Arial", 12),
    fg="white",
    bg="#18212f"
)

status.pack()

readings = tk.Label(
    root,
    text="Left: 0     Right: 0",
    font=("Arial", 14),
    fg="white",
    bg="#18212f"
)

readings.pack(pady=5)

angle_display = tk.Label(
    root,
    text="Panel angle: 0°",
    font=("Arial", 16, "bold"),
    fg="#65d6a5",
    bg="#18212f"
)

angle_display.pack(pady=5)

# -----------------------------
# DRAWING THE PANEL
# -----------------------------

def draw_scene():

    canvas.delete("all")

    # Ground
    canvas.create_line(
        0, 350, 780, 350,
        fill="#718096", width=3
    )

    # Sun
    canvas.create_oval(
        620, 40, 690, 110,
        fill="#ffd166", outline=""
    )

    canvas.create_text(
        655, 125,
        text="LIGHT SOURCE",
        fill="white",
        font=("Arial", 10)
    )

    # Panel pivot
    cx = 390
    cy = 260

    # Convert angle to radians
    rad = math.radians(panel_angle)

    length = 220
    thickness = 18

    # Panel corners relative to pivot
    corners = [
        (-length/2, -thickness/2),
        (length/2, -thickness/2),
        (length/2, thickness/2),
        (-length/2, thickness/2)
    ]

    points = []

    for x, y in corners:

        # Rotate coordinates
        rotated_x = x * math.cos(rad) + y * math.sin(rad)
        rotated_y = -x * math.sin(rad) + y * math.cos(rad)

        points.extend([
            cx + rotated_x,
            cy + rotated_y
        ])

    # Draw solar panel
    canvas.create_polygon(
        points,
        fill="#2878b5",
        outline="#a5d8ff",
        width=3
    )

    # Panel support
    canvas.create_line(
        cx, cy,
        cx, 350,
        fill="#cbd5e0",
        width=5
    )

    # Pivot
    canvas.create_oval(
        cx-8, cy-8,
        cx+8, cy+8,
        fill="#f6ad55",
        outline=""
    )

    canvas.create_text(
        390, 385,
        text="VIRTUAL SOLAR PANEL",
        fill="white",
        font=("Arial", 11)
    )

# -----------------------------
# TRACKING ALGORITHM
# -----------------------------

def track_light():

    global panel_angle
    global left_value, right_value

    if left_value + right_value > 0:

        # Normalize the difference
        error = (right_value - left_value) / (
            right_value + left_value
        )

        # Ignore small differences
        if abs(error) > DEAD_ZONE:

            if error > 0:
                panel_angle += MOVEMENT_SPEED

            else:
                panel_angle -= MOVEMENT_SPEED

    # Restrict panel movement
    panel_angle = max(
        MIN_ANGLE,
        min(MAX_ANGLE, panel_angle)
    )

# -----------------------------
# READ ARDUINO DATA
# -----------------------------

def read_sensors():

    global left_value, right_value

    if arduino is not None:

        try:
            while arduino.in_waiting:

                line = arduino.readline().decode(
                    "utf-8"
                ).strip()

                if line:

                    values = line.split(",")

                    if len(values) == 2:

                        left_value = int(values[0])
                        right_value = int(values[1])

                        track_light()

        except (ValueError, serial.SerialException):
            pass

    # Update interface
    readings.config(
        text=f"Left: {left_value}     Right: {right_value}"
    )

    angle_display.config(
        text=f"Panel angle: {panel_angle:.1f}°"
    )

    if arduino is None:
        status.config(text="Arduino disconnected")
    else:
        status.config(text="Tracking light...")

    draw_scene()

    # Repeat every 30 milliseconds
    root.after(30, read_sensors)

# -----------------------------
# MANUAL TEST CONTROLS
# -----------------------------

def manual_left(event):
    global panel_angle
    panel_angle = max(MIN_ANGLE, panel_angle - 5)
    draw_scene()
    angle_display.config(text=f"Panel angle: {panel_angle:.1f}°")

def manual_right(event):
    global panel_angle
    panel_angle = min(MAX_ANGLE, panel_angle + 5)
    draw_scene()
    angle_display.config(text=f"Panel angle: {panel_angle:.1f}°")

root.bind("<Left>", manual_left)
root.bind("<Right>", manual_right)

# Start simulation
draw_scene()
root.after(30, read_sensors)

root.mainloop()

if arduino is not None:
    arduino.close()