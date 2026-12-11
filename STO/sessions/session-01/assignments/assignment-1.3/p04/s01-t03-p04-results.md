# Assignment 1.3 – RC time constant, pair 04

## Circuit and settings
- Pair 04 is even, so the two 10 kΩ resistors are in **parallel**: R = 5 kΩ.
- C = 100 µF electrolytic (+ to the GPIO34 node, − to GND).
- Drive pin GPIO18, measurement pin GPIO34 (ESP32 ADC, 11 dB attenuation).
- **SAMPLE_MS = 20 ms**, **PHASE_MS = 3000 ms**.
- A `delay(3000)` was added at the start of `setup()` so the serial monitor captures the header lines; it does not affect the measurement phases.

## HIGH drive voltage
No multimeter was available at home, so the 3V3 rail could not be measured. We used the **nominal 3.30 V** as the HIGH drive voltage. The ADC cannot measure it either, because it saturates at 3.155 V. **Meter measurement of the 3V3 rail: Pending – no multimeter available**, to be repeated in Session 2.

## Prediction
τ = R × C = 5 kΩ × 100 µF = **0.500 s = 500 ms**

## Measured τ (phase 1, charging)
Target = 63.2 % × 3.30 V = **2.086 V (2086 mV)**

The two consecutive phase 1 samples that bracket the target are:

| t (ms) | ADC (mV) |
|---|---|
| 560 | 2074 |
| 580 | 2114 |

Neither sample equals the target, so we interpolate:

- fraction = (2086 − 2074) / (2114 − 2074) = 11.6 / 40 = 0.29
- 0.29 × 20 ms = 5.8 ms
- **τ ≈ 560 + 5.8 = 565.8 ms**

Deviation = 100 × (565.8 − 500) / 500 = **+13.2 %**, which is within ±20 %.

Cross-check from the discharge (phase 2): the voltage falls to 36.8 % of 3.30 V (1214 mV) at about **600 ms**, which agrees with the charging result.

## Clipped samples
- Phase 1 from **t = 1860 ms to 2980 ms** and phase 2 at **t = 20 ms** read 3155 mV: the ADC is saturated (upper limit), so the real voltage is higher.
- Phase 2 from **t = 2080 ms to 2980 ms** reads 142 mV: this is the ADC's lower floor, the capacitor is effectively discharged.
- Neither clipped region is used for the τ calculation (the 63.2 % point is at about 2.09 V, well inside the valid range).

## Choice of SAMPLE_MS = 20 ms
The sample spacing must be at most τ/10 = 50 ms. With 20 ms we get 25 samples per τ, so the 63.2 % point is bracketed by two samples only 20 ms apart. The interpolation error is therefore small compared to τ (at most a few ms, under 1 %).

## Choice of PHASE_MS = 3000 ms
Each phase must last at least 5τ = 2500 ms so the capacitor is practically fully charged (99.3 %) and fully discharged before the next phase starts. 3000 ms = 6τ leaves margin, and the log confirms the voltage settles at both ends (ceiling in phase 1, floor in phase 2) before the phase ends.

## Explanation of the deviation
- **Component tolerance:** electrolytic capacitors often have a tolerance of ±20 %, and the resistors ±5 %. A capacitor about 13 % above 100 µF alone explains the result.
- **Drive voltage:** the real 3V3 rail may differ slightly from the nominal 3.30 V, which shifts the 63.2 % target voltage. A meter reading (pending) would remove this uncertainty.
- **ADC accuracy:** the ESP32 ADC has offset and gain errors of tens of millivolts, which move the measured crossing time by a few milliseconds.
- **Sample spacing:** with 20 ms samples, the linear interpolation between two points adds only a small error (a few ms) because the curve is nearly straight over 20 ms.