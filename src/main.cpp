#include <Arduino.h>
#include <Servo.h>

Servo myServo;
byte servoPin = 9;

void setup() {
  Serial.begin(115200);
  myServo.attach(servoPin);
  myServo.write(90);  
  pinMode(4, OUTPUT);
  pinMode(5, OUTPUT);
  pinMode(3, OUTPUT);
}

void loop() {
  digitalWrite(4, HIGH);
  digitalWrite(5, LOW);
  
  if (Serial.available() > 0) {
    String inputData = Serial.readStringUntil('\n'); 

    if (inputData.startsWith("S")) {
      int semiColonIndex = inputData.indexOf(';');
      
      if (semiColonIndex != -1) {
        int angle = inputData.substring(1, semiColonIndex).toInt();
        int speed = inputData.substring(semiColonIndex + 2).toInt();
        
        myServo.write(angle);

        analogWrite(3, speed);
        
        Serial.print("steering: "); Serial.print(angle);
        Serial.print(" | throttle: "); Serial.println(speed);
      }
    }
  }
}