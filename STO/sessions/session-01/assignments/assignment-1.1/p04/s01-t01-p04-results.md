# Assignment 1.1 – Blink signature, pair 04

## Settings
- PAIR = 4, VERSION N = (4 mod 5) + 2 = 6
- PULSE_MS = 200 ms, PAUSE_MS = 1000 + 100 × 4 = 1400 ms
- LED on GPIO2 (on-board LED)
- A `delay(3000)` at the start of `setup()` gives the serial monitor time to open, so the start message is captured. It runs once and does not affect the blink period.

## Prediction
T = 2 × N × PULSE_MS + PAUSE_MS = 2 × 6 × 200 + 1400 = **3800 ms**

## Measurement
Start message in log: `E01 pair 4 version 6 on GPIO2`

| Period | First ON of group (ms) | First ON of next group (ms) | Measured (ms) | Predicted (ms) | Difference (ms) |
|---|---|---|---|---|---|
| 1 | 3020 | 6820 | 3800 | 3800 | 0 |
| 2 | 6820 | 10620 | 3800 | 3800 | 0 |
| 3 | 10620 | 14420 | 3800 | 3800 | 0 |
| 4 | 14420 | 18220 | 3800 | 3800 | 0 |
| 5 | 18220 | 22020 | 3800 | 3800 | 0 |
| 6 | 22020 | 25820 | 3800 | 3800 | 0 |

All six measured periods are within ±10 ms of the prediction. Each group contains exactly 6 ON pulses.

## Explanation
A steady light only shows that the board has power or that some program set a pin high, so it cannot tell different programs apart. A blink pattern of six 200 ms pulses followed by a 1400 ms pause is unique to our pair 4 firmware, and it matches the start message in the log, so it proves which program is actually running.
