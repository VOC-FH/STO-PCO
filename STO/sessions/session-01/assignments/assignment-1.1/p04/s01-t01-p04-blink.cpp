#include <Arduino.h>

constexpr uint8_t LED_PIN = 2; // On-board LED (LED_BUILTIN).
constexpr uint8_t PAIR = 4;
constexpr uint8_t VERSION = 6;
constexpr uint32_t PULSE_MS = 200;
constexpr uint32_t PAUSE_MS = 1400;

void setup() {
    delay(3000);
    pinMode(LED_PIN, OUTPUT);
    Serial.begin(115200);
    Serial.printf("E01 pair %u version %u on GPIO%u\n", PAIR, VERSION, LED_PIN);
}

void loop() {
    for (uint8_t pulse = 0; pulse < VERSION; ++pulse) {
        digitalWrite(LED_PIN, HIGH);
        Serial.printf("%lu,on\n", static_cast<unsigned long>(millis()));
        delay(PULSE_MS); // Hold the LED on.
        digitalWrite(LED_PIN, LOW);
        Serial.printf("%lu,off\n", static_cast<unsigned long>(millis()));
        delay(PULSE_MS);
    }
    delay(PAUSE_MS);
}