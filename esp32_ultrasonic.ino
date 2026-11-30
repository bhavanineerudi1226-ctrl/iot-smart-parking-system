// ESP32 + HC-SR04 example. Adjust pins and distance threshold for your hardware.
const int TRIG_PIN = 5;
const int ECHO_PIN = 18;
const int LED_PIN = 2;
const float OCCUPIED_DISTANCE_CM = 25.0;

void setup() {
  Serial.begin(115200);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  pinMode(LED_PIN, OUTPUT);
}

void loop() {
  digitalWrite(TRIG_PIN, LOW); delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH); delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  long duration = pulseIn(ECHO_PIN, HIGH, 30000);
  float distance = duration * 0.0343 / 2.0;
  bool occupied = duration > 0 && distance < OCCUPIED_DISTANCE_CM;
  digitalWrite(LED_PIN, occupied ? HIGH : LOW);
  Serial.print("{\"slot_id\":1,\"occupied\":");
  Serial.print(occupied ? "true" : "false");
  Serial.println("}");
  delay(1000);
}
