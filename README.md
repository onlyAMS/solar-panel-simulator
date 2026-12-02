# Automatic Solar Panel Simulator

## Overview

An automatic solar panel tracking system that uses two Light Dependent Resistors (LDRs) to detect the direction of incoming light and adjust the panel's orientation accordingly.

The project combines Arduino-based sensor data acquisition with a Python simulation and a machine learning model to estimate the time of day from light sensor readings.

## Detection System

Two LDRs are positioned side by side, separated by a divider that creates a difference in their exposure to incoming light.

- When the light source is directly ahead, both LDRs receive approximately equal light.
- When the light source shifts towards one side, the corresponding LDR receives more light than the other.
- The difference between the sensor readings provides information about the direction of the light source.

The Arduino collects the sensor readings and transmits them to the Python application through serial communication.

## Tech Stack

### Hardware
1. Arduino board
2. Two Light Dependent Resistors (LDRs)
3. One potentiometer (used as variable resistors)
4. Breadboard and jumper wires

### Software
1. Python
2. NumPy
3. Scikit-learn
4. Joblib
5. PySerial
6. Tkinter (simulation interface)

## Machine Learning Approach

The project uses a classification model to estimate the time of day (between 6:00 and 18:00) using the readings from the two LDRs.

The predicted time is subsequently mapped to a panel angle, allowing the simulated panel to follow the estimated movement of the sun.

A linear regression model was initially explored but proved insufficient for capturing the relationship between the sensor readings and time.

A Random Forest Classifier was therefore adopted.

## Setup and Usage

### 1. Generate Training Data

Use `creating_data.py` to collect sensor readings and generate a dataset for training the regression model.

### 2. Train the Model

Train a classification model using the generated dataset and save the trained model for later use.

### 3. Configure Arduino

Upload the appropriate Arduino sketch and ensure that the serial output follows this format:

```cpp
Serial.print(leftValue);
Serial.print(",");
Serial.println(rightValue);
```

The Python application expects two comma-separated integer values per line.

### 4. Run the Simulation

Ensure that:
- The Arduino is connected to the correct COM port.
- The trained model is saved in the `models` directory.
- The required Python dependencies are installed.

Run the main Python application to start the simulation.

## Demonstration

https://github.com/user-attachments/assets/53e8c430-81fa-4d78-ae07-4b09508f5533

## Hardware Notes

For this implementation, potentiometers are used as variable resistors instead of the traditional 10kΩ fixed resistors.

This allows the resistance to be adjusted manually during testing. Ideally, the potentiometers should initially be set around their middle positions and calibrated to obtain suitable sensor readings.

Traditional 10kΩ resistors can also be used.

### Wiring Diagram

<p align="center">
    <img src="assets/Dual LDR Arduino Wiring Guide.png" width="500">
</p>

## Limitations and Future Improvements

- The current implementation estimates the time of day rather than calculating the sun's actual position.
- Sensor readings can fluctuate due to changes in ambient lighting.
- The classification model fits too closely to the selected times.
- Actual solar tracking would require additional parameters such as geographical location, date, and solar elevation.

Future improvements could include prediction smoothing, more accurate solar position calculations, and physical servo-controlled panel positioning.
This project is merely a prototype for future builds.
