# Assignment 2.1 · Calibrate your light index and test the DAC

**Deadline.** Fri, 8 Jan 2027, 23:59 (Europe/Vienna).

**Goal.** Compare light measurements across three conditions and measure how a small load changes the DAC output.

1. Follow the [Exercise 2.1 core route](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/sessions/session-02/session-02.pdf#nameddest=ldr-layout) to wire and calibrate the divider with e05-adc.
2. Open [e05-adc](../../exercises/e05-adc/) if it is closed.
3. Enter your measured supply in `SUPPLY_MV`.
4. Enter the lit reference in `LIGHT_MV`.
5. Enter the covered reference in `DARK_MV`.
6. Calculate your assigned window as `2^(1 + P mod 4)`.
7. Calculate your `REPORT_MS` as `200 + 20P` in milliseconds.
8. Predict the ratio of the averaged spread to the single-sample spread using `1/sqrt(WINDOW)`.
9. Set `WINDOW = 1` for the baseline.
10. Set the calculated `REPORT_MS`.
11. Save the source.
12. Close any open serial monitor.
13. Click Build in [VS Code](../../../session-01/setup.md#use-the-vs-code-buttons) or Verify in [Arduino IDE](../../../session-01/setup.md#use-arduino-ide).
14. Click Upload in your IDE.
15. Open Monitor or Serial Monitor.
16. Record a steady segment at each of three light conditions.
17. Save the [original baseline log](../../../session-01/setup.md#save-output-you-can-evaluate).
18. Set `WINDOW` to your calculated value.
19. Save the source.
20. Close any open serial monitor.
21. Click Build or Verify.
22. Click Upload.
23. Open Monitor or Serial Monitor.
24. Record the same three conditions after `FILLING` ends.
25. Save the original averaged log.
26. Calculate the standard deviation of `mean_mV` for equal-sized steady segments.
27. Compare the observed spread ratio with your prediction.
28. Calculate LDR resistance at one point from your measured supply and tap.
29. Unplug USB.
30. Remove the jumper between E15 and F15.
31. Plug in USB.
32. Open Monitor or Serial Monitor.

    → Expect: `INVALID_RANGE` with no mean, resistance or index.

33. Save the original invalid log.
34. Unplug USB.
35. Reconnect E15 to F15.
36. Calculate your DAC code as `220 + 4*(P mod 8)`.
37. Open the source in [e05-adc](../../exercises/e05-adc/).
38. Wire the red LED and fixed 1 kΩ resistor with USB still unplugged as shown in the [LED exercise](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/sessions/session-02/session-02.pdf#nameddest=dac-led).

    a. Connect GPIO25 to A25 with M–F.
    b. Put the 1 kΩ resistor across C25 and C20.
    c. Put the long LED leg (anode) in E20.
    d. Put the short leg (cathode, flat side) in F25.
    e. Leave the jumper from H25 to the negative rail out for the open reading.

    Use the prepared bench from the divider activity. Keep ESP32 GND connected to the negative rail.

39. Set `DAC_MODE = DacMode::LED_SWEEP`.
40. Set `DAC_HOLD_CODE` to your assigned code.
41. Save the source.
42. Plug in USB.
43. Close any open serial monitor.
44. Click Build or Verify.
45. Click Upload.
46. Open Monitor or Serial Monitor.

    → Expect: the same assigned code repeats every 2 s.

47. Set the meter to DC volts.
48. Measure `U_open` with red on D25 and black on the negative rail.
49. Unplug USB.
50. Connect H25 to the negative rail with M–M.
51. Plug in USB.
52. Open Monitor or Serial Monitor.

    → Expect: the assigned code repeats again.

53. Measure `U_load` with red on D25 and black on the negative rail.
54. Measure `U_R` with red on D25 and black on D20.
55. Calculate current as `I_load = U_R / 1000 Ω` with `U_R` in volts.
56. Estimate `R_out = (U_open − U_load) / I_load` in ohms.

    → If the drop or current is below meter resolution, record the readings and resolution and explain why the estimate is unresolved.

57. Predict onset by rounding `255 × V_F / U_S` up to the next integer, with both voltages in volts.

    Use 2.0 V as the illustrative red LED forward voltage unless you have its data sheet. With a 3.30 V supply the model gives code 155, and the first default sweep code at or above it is 160.

58. Set `DAC_HOLD_CODE = -1`.
59. Save the source.
60. Close the serial monitor.
61. Click Build or Verify.
62. Click Upload.
63. Open Monitor or Serial Monitor.
64. Record the first code where the LED glows in steady room light.

    → If no glow is visible after the full sweep, check the LED polarity and resistor. If that still gives no visible glow, record the range you observed and the two voltage readings.

65. Save the original DAC sweep log.
66. Write one sentence explaining why brightness is not proportional to code.
67. Unplug USB.
68. Remove the LED, its resistor and the GPIO25 and H25 jumpers.
69. Restore `DAC_MODE = DacMode::OFF`.
70. Restore `WINDOW = 1`.
71. Restore `REPORT_MS = 200`.
72. Save the source.
73. Plug in USB.
74. Close any open serial monitor.
75. Click Build or Verify.
76. Click Upload.
77. Open Monitor or Serial Monitor.

    → Expect: the light-divider CSV returns.

78. Submit under `STO/sessions/session-02/assignments/assignment-2.1/p<PP>/` using [the shared submission steps](../README.md#save-and-submit-in-your-fork).

## Evidence files

| Name | Contents |
| --- | --- |
| `s02-t01-p<PP>-baseline.log` | WINDOW 1 and all three light conditions |
| `s02-t01-p<PP>-averaged.log` | Assigned window at the same light conditions |
| `s02-t01-p<PP>-invalid.log` | The open tap and invalid flag |
| `s02-t01-p<PP>-results.md` | Settings, anchors, light levels, resistance calculation and predicted versus observed spread |
| `s02-t01-p<PP>-setup.jpg` or `.png` | Setup and pair number |

Use the [shared photo rule](../README.md#save-and-submit-in-your-fork) for your photo.

## Done when

- [ ] Your settings match P and both measured reference voltages appear.
- [ ] The same three conditions and report interval appear in both successful runs.
- [ ] Equal-sized steady samples support a predicted versus observed spread comparison.
- [ ] One resistance calculation uses measured voltage and explicit units.
- [ ] The original fault log shows `INVALID_RANGE`.
- [ ] The DAC measurements at your assigned code include the open and loaded output, the resistor drop, and the resulting current and resistance estimate or a measurement-resolution explanation.
- [ ] The predicted and observed glow thresholds are compared using the original DAC log, with one sentence explaining nonlinear dimming.
- [ ] The setup photo and original logs appear in the pair folder.
