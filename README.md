# Automatic Solar Panel Simulator

### Overview:
This project aims to simulate a sensor controlled solar panel that adjusts its position to receive the maximum amount of sunlight from the sun

### Detection interface:
Two light dependent resistors separated by a divider send resistance values to the python simulator via serial communication and the simulator adjusts its position accordingly.

### Tech Stack:
1. Arduino board
2. 2 LDRs
3. Boilerplate Simulator


### Notes:
The boilerplate simulator is expecting sensor values via 

    Serial.print(leftValue);
    Serial.print(",");
    Serial.println(rightValue);



