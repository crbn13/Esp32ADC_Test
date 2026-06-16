// Simple blink sketch for ESP32
// LED pin varies by board - GPIO 2 is common for WROOM32, GPIO 8 for many C3 boards

void setup() {

  analogReadResolution(7);
  // pinMode(23, OUTPUT);
  pinMode(D7, OUTPUT);
  // pinMode(1, OUTPUT);
  pinMode(D6, OUTPUT);
  pinMode(D5, OUTPUT);
  pinMode(D4, OUTPUT);
  pinMode(D3, OUTPUT);
  pinMode(D2, OUTPUT);
  pinMode(D1, OUTPUT);

}
short adc = 0;

void loop() {
  for (int i = 0; i < 1000; i++) {
    adc = analogRead(A0);
    

    //   digitalWrite(23, 0);
    // digitalWrite(22, 0);
    // // digitalWrite(1, (adc & 0b00100000));
    // digitalWrite(3, 0);
    // digitalWrite(21, 0);
    // digitalWrite(19, 0);
    // digitalWrite(18, 0);
    // digitalWrite(5, 0);
    // digitalWrite(17, 0);

    // digitalWrite(23, (adc & 0b10000000));
    digitalWrite(D7, (adc & 0b01000000));
    // digitalWrite(1, (adc & 0b00100000));
    digitalWrite(D6,  (adc & 0b00100000));
    digitalWrite(D5, (adc & 0b00010000));
    digitalWrite(D4, (adc & 0b00001000));
    digitalWrite(D3, (adc & 0b00000100));
    digitalWrite(D2,  (adc & 0b00000010));
    digitalWrite(D1, 1);
    digitalWrite(D1, 0);
    digitalWrite(D1, (adc & 0b00000001));

  }

  // Serial.println(+adc);
  // delay(1000);
}