import joblib
import numpy as np
import serial
import time
import tkinter as tk
import math


PORT = "COM5"
BAUD_RATE = 9600

arduino = serial.Serial(PORT, BAUD_RATE, timeout=0.1)

time.sleep(2)

arduino.reset_input_buffer()


model = joblib.load('models/random_forest_model.pkl')


time_value = 12

MIN_TIME = 6
MAX_TIME = 18



panel_angle = 0

MIN_ANGLE = -60
MAX_ANGLE = 60

# GUI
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


readings_label = tk.Label(
    root,
    text="West: 0     East: 0",
    font=("Arial", 14),
    fg="white",
    bg="#18212f"
)

readings_label.pack(pady=5)


time_display = tk.Label(
    root,
    text="Predicted time: 12:00",
    font=("Arial", 14),
    fg="white",
    bg="#18212f"
)

time_display.pack()


angle_display = tk.Label(
    root,
    text="Panel angle: 0°",
    font=("Arial", 16, "bold"),
    fg="#65d6a5",
    bg="#18212f"
)

angle_display.pack(pady=5)


# DRAWING THE PANEL
def draw_scene():

    canvas.delete("all")

    # Ground
    canvas.create_line(
        0, 350, 780, 350,
        fill="#718096",
        width=3
    )


    # Panel pivot
    cx = 390
    cy = 260

    rad = math.radians(panel_angle)

    length = 220
    thickness = 18

    corners = [
        (-length/2, -thickness/2),
        (length/2, -thickness/2),
        (length/2, thickness/2),
        (-length/2, thickness/2)
    ]

    points = []

    for x, y in corners:

        rotated_x = x * math.cos(rad) + y * math.sin(rad)
        rotated_y = -x * math.sin(rad) + y * math.cos(rad)

        points.extend([
            cx + rotated_x,
            cy + rotated_y
        ])

    # Solar panel
    canvas.create_polygon(
        points,
        fill="#2878b5",
        outline="#a5d8ff",
        width=3
    )

    # Support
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


# TRACKING ALGORITHM

def track_light():

    global panel_angle

    current_time = max(
        MIN_TIME,
        min(MAX_TIME, time_value)
    )

    panel_angle = (
        (current_time - MIN_TIME) /
        (MAX_TIME - MIN_TIME)
    ) * (MAX_ANGLE - MIN_ANGLE) + MIN_ANGLE


# READ ARDUINO DATA

def get_ldr_values():

    if arduino.in_waiting:

        data = arduino.readline().decode(
            'utf-8'
        ).strip()

        if not data:
            return None

        try:

            values = data.split(',')

            west_ldr = int(values[0])
            east_ldr = int(values[1])

            return west_ldr, east_ldr

        except (ValueError, IndexError):

            return None

    return None


# PREDICT TIME
def predict_time(west_ldr, east_ldr):

    reading = np.array([
        [west_ldr, east_ldr]
    ])

    prediction = model.predict(reading)

    return float(prediction[0])


# MAIN SIMULATION LOOP
def update_simulation():

    global time_value

    try:
        sensor_readings = get_ldr_values()

        if sensor_readings is not None:

            west_ldr, east_ldr = sensor_readings

            time_value = predict_time(
                west_ldr,
                east_ldr
            )

            readings_label.config(
                text=f"West: {west_ldr}     East: {east_ldr}"
            )

            status.config(
                text="Sensor data received - Prediction active"
            )

        track_light()

        time_display.config(
            text=f"Predicted time: {time_value:.2f}"
        )

        angle_display.config(
            text=f"Panel angle: {panel_angle:.1f}°"
        )

        draw_scene()

    except (serial.SerialException, ValueError) as e:

        status.config(
            text=f"Error: {e}"
        )

    root.after(30, update_simulation)


draw_scene()

root.after(30, update_simulation)

root.mainloop()


arduino.close()

print("Done!")
