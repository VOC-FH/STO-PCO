# Assignment 1.1 – Blink

**Pair:** 03  
**Firmware version:** 5  
**LED pin:** GPIO23

## Predicted period

We expected five flashes per group. For each flash, the LED is on for 200 ms and off for 200 ms. After the fifth flash, the program adds a 1300 ms pause. The predicted time from the first flash of one group to the first flash of the next is:

`5 × (200 ms + 200 ms) + 1300 ms = 3300 ms`

## Measured periods

We used the first `on` timestamp from each of four consecutive groups.

| Groups | Start timestamps | Measured period | Difference from prediction |
|---|---|---:|---:|
| 1 → 2 | 3318 ms − 18 ms | 3300 ms | 0 ms |
| 2 → 3 | 6618 ms − 3318 ms | 3300 ms | 0 ms |
| 3 → 4 | 9918 ms − 6618 ms | 3300 ms | 0 ms |

All three periods matched the prediction within the required ±10 ms.

## Explanation

A steady light shows that the output is on, while five flashes per group give version 5 a recognizable pattern. The startup banner identifies the version, and the serial timestamps confirm that it produced the predicted timing.