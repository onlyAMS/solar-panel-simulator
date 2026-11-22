const int sensor1 = A0;
const int sensor2 = A1;

void setup() {
  pinMode(sensor1, INPUT);
  pinMode(sensor2, INPUT);
  Serial.begin(9600);
}

void loop() {
  int reading1 = analogRead(sensor1);
  int reading2 = analogRead(sensor2);
  Serial.print(reading1);
  Serial.print(",");
  Serial.println(reading2);

  delay(200);
}

