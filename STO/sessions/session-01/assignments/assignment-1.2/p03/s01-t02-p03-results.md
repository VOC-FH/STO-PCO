# Assignment 1.2 – Divider and LED

**Pair:** 03

A multimeter was unavailable during the final test, so direct DC voltage measurements could not be recorded for this setup.

## Voltage divider

R1 = 22 kΩ from 3V3 to the tap. R2 = 10 kΩ from the tap to GND. GPIO34 reads the tap.

| Quantity | Predicted | Multimeter (DC) | ADC |
|---|---:|---|---:|
| Supply voltage | 3.30 V nominal | Not measured | N/A |
| Tap voltage | 1.031 V at nominal supply | Not measured | Approximately 1.046 V after the first sample |

At the nominal supply voltage, the predicted tap voltage is 3.30 V × 10/32 = 1.03125 V.

The ESP32 capture contains 44 readings from 350 ms to 15,400 ms, with a 350 ms interval. The first reading was 1030 mV. Subsequent readings ranged from 1044 to 1048 mV. A typical reading of 1046 mV is about 15 mV above the nominal prediction.

An ADC-to-multimeter comparison requires a direct measurement at the tap.

## LED circuit

The predictions below use a 330 Ω resistor and a steady HIGH output.

| Quantity | Predicted | Multimeter / calculated from measurements | ADC |
|---|---:|---|---|
| GPIO23 voltage to GND, U_GPIO | 3.30 V | Not measured | N/A |
| Voltage across the resistor, U_R | 1.30 V | Not measured | N/A |
| Voltage across the LED, U_LED | 2.00 V | Not measured | N/A |
| LED current, I | 3.94 mA | Requires measured U_R | N/A |
| Resistor power, P_R | 5.12 mW | Requires measured U_R | N/A |
| Loop residual | 0 V | Requires all three DC voltage measurements | N/A |

The nominal resistor drop is 3.30 V − 2.00 V = 1.30 V. The predicted current is 1.30 V / 330 Ω ≈ 3.94 mA, and the predicted resistor power is (1.30 V)² / 330 Ω ≈ 5.12 mW.

The loop residual, abs(U_GPIO − U_R − U_LED), quantifies how closely the measured voltage drops across the resistor and LED add up to the measured GPIO voltage.
