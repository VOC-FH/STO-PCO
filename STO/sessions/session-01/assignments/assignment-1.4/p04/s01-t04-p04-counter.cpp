#include <Arduino.h>

constexpr uint8_t INPUT_PIN = 32;
constexpr uint8_t LED_PIN = 23;
constexpr uint32_t STABLE_MS = 20;
constexpr uint32_t ALIVE_MS = 1400;  // pair 04: 1000 + 100 * 4
int candidate = HIGH;
int accepted = HIGH;
uint32_t candidateSince = 0;
uint32_t lastAlive = 0;  // previous report time, kept outside loop()
uint32_t pressCount = 0;
bool ledHigh = false;

void setup() {
    delay(3000);
    pinMode(INPUT_PIN, INPUT);
    pinMode(LED_PIN, OUTPUT);
    digitalWrite(LED_PIN, LOW);
    Serial.begin(115200);
    candidate = digitalRead(INPUT_PIN);
    accepted = candidate;
    candidateSince = millis();
    lastAlive = candidateSince;
    Serial.println("E04 debounce: t_ms,accepted_level,press_count");
}

void loop() {
    const uint32_t now = millis();
    const int observed = digitalRead(INPUT_PIN);
    if (observed != candidate) {
        candidate = observed;
        candidateSince = now;
    }
    if (candidate != accepted && now - candidateSince >= STABLE_MS) {
        accepted = candidate;
        if (accepted == LOW) {
            ++pressCount;
            ledHigh = !ledHigh;                          // flip LED only on an accepted LOW
            digitalWrite(LED_PIN, ledHigh ? HIGH : LOW);
        }
        Serial.printf("%lu,%u,%lu\n", static_cast<unsigned long>(now), accepted, static_cast<unsigned long>(pressCount));
    }
    if (now - lastAlive >= ALIVE_MS) {                   // elapsed-time test, no delay()
        lastAlive = now;                                 // update only when a report is due
        Serial.printf("%lu,alive\n", static_cast<unsigned long>(now));
    }
}