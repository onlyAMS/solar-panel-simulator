import serial
import csv
import time

PORT = "COM5"
BAUD_RATE = 9600

arduino = serial.Serial(PORT, BAUD_RATE, timeout=1)

time.sleep(2)

def get_ldr_values(arduino):

    data = arduino.readline().decode('utf-8').strip()

    if not data:
        return None

    try:
        values = data.split(',')

        ldr1 = int(values[0])
        ldr2 = int(values[1])

        return ldr1, ldr2

    except (ValueError, IndexError):
        return None

def save_data(readings, label, filename='ldr_data.csv'):

    with open(filename, 'a', newline='') as file:

        writer = csv.writer(file)

        writer.writerow([*readings, label])
        print("Saved row to file")

while True:

    readings = get_ldr_values(arduino)

    if readings is not None:
        save_data(readings, )

