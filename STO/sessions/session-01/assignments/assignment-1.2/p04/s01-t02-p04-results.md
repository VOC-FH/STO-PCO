# Assignment 1.2 – Divider and LED, pair 04

**Note on measurement method:** No multimeter was available at home. All "ADC" values were measured with the ESP32 ADC on GPIO34 (`analogReadMilliVolts`, 11 dB attenuation). The meter column is marked **Pending – no multimeter available**; we will repeat these measurements with a meter in Session 2.

Settings: REPORT_MS = 200 + 50 × 4 = **400 ms**. The starter was extended to drive GPIO23 HIGH so the LED loop and the divider could both be measured with the ADC; a `delay(3000)` at the start of `setup()` lets the monitor capture the header line.

## Divider table (R1 = 22 kΩ, R2 = 10 kΩ, tap on GPIO34)

| Quantity | Predicted | Meter | ADC |
|---|---|---|---|
| 3V3 supply | 3.30 V (nominal) | Pending – no multimeter | not measurable (above ADC range) |
| Tap voltage | 3.30 V × 10 / 32 = **1.031 V** | Pending – no multimeter | **1.076 V** (mean of log, 1.071–1.078 V) |

- Consecutive log timestamps are 400 ms apart, matching REPORT_MS.
- ADC vs prediction: +0.045 V (+4.4 %).

**Explanation:** With 5 % resistor tolerance the tap can lie between about 0.96 V and 1.10 V, so 1.076 V is inside the expected range. The ESP32 ADC also has an offset and gain error of tens of millivolts, and the real 3V3 rail may differ slightly from 3.30 V. A meter reading of the tap and the supply (pending) would separate these two effects.

## LED loop table (GPIO23 → 330 Ω → red LED → GND)

| Quantity | Predicted | Meter | ADC |
|---|---|---|---|
| U_GPIO | 3.30 V | Pending – no multimeter | ≥ 3.155 V (ADC saturated) |
| U_LED | ≈ 2.0 V (typical red LED) | Pending – no multimeter | **2.414 V** |
| U_R | 3.30 − 2.0 = 1.30 V | Pending – no multimeter | 3.30 − 2.414 = **0.886 V** (calculated) |
| LED current I = U_R / 330 Ω | 3.9 mA | Pending | **2.7 mA** (calculated) |
| Resistor power P = U_R × I | 5.1 mW | Pending | **2.4 mW** (calculated) |

U_R, I and P in the ADC column are **calculated** from the ADC value of U_LED and the nominal 3.30 V GPIO level, not measured directly.

**Loop residual:** U_GPIO − (U_R + U_LED) cannot be evaluated independently, because U_GPIO is above the ADC range and U_R was calculated from it. Marked **Pending** until meter measurements are available.

**Explanation:** Our LED drops 2.41 V, more than the typical 2.0 V assumed, so less voltage is left across the resistor and the current is lower (2.7 mA instead of 3.9 mA). The ESP32 ADC is less accurate near the top of its range, so the U_LED value may be off by up to about 0.1 V.