# Assignment 2.2 · Can we trust the lux value?

**Deadline.** Fri, 8 Jan 2027, 23:59 (Europe/Vienna).

**Goal.** Compare two readings at five light levels and show that a missing reply is distinct from a measurement.

1. Check the GY-302 pull-up resistance with USB out as on the [Exercise 2.2 pull-up slide](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/sessions/session-02/session-02.pdf#nameddest=iic-pullups).
2. Wire the GY-302 as on the [GY-302 wiring slide](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/sessions/session-02/session-02.pdf#nameddest=iic-wiring).
3. Wire the LDR divider as on the [LDR wiring slide](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/sessions/session-02/session-02.pdf#nameddest=ldr-layout) with USB out.
4. Measure fresh covered and lit reference voltages as on the [reference-point slide](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/sessions/session-02/session-02.pdf#nameddest=ldr-calibration) if you changed the LDR divider or have no readings.
5. Open [e06-i2c](../../exercises/e06-i2c/).
6. Choose H-Res for even P or L-Res for odd P.
7. Set `MODE` to `0x20` for H-Res or `0x23` for L-Res.
8. Set `REPORT_MS` to `150 + 30P` in milliseconds.
9. Enter the lit reference mV from your unchanged [e05-adc](../../exercises/e05-adc/) divider in `LIGHT_MV`.
10. Enter the covered reference mV from that divider in `DARK_MV`.
11. Set `ADDRESS = 0x23`.
12. Save the source.
13. Close any open serial monitor.
14. Click Build in [VS Code](../../../session-01/setup.md#use-the-vs-code-buttons) or Verify in [Arduino IDE](../../../session-01/setup.md#use-arduino-ide).
15. Plug in USB if it is disconnected.
16. Click Upload in your IDE.
17. Open Monitor or Serial Monitor.
18. Reset with RST to capture the scan.
19. Record five steady light levels with both sensors facing the same lamp.
20. Save the [original comparison log](../../../session-01/setup.md#save-output-you-can-evaluate).
21. Copy five paired `lux` and `index_pct` values into a spreadsheet.
22. Insert a scatter plot with lux on x and index on y.
23. Label the axes **BH1750 illuminance (lx)** and **LDR index (%)**.
24. Save the plot.
25. Write what the plotted points say about agreement.
26. Set `ADDRESS = 0x5C` while ADDR remains grounded.
27. Save the source.
28. Close any open serial monitor.
29. Click Build or Verify.
30. Click Upload.
31. Open Monitor or Serial Monitor.
32. Press RST with capture running.

    → Expect: The scan still lists `0x23` and the rows say `NACK` with no lux value.

33. Save the original NACK log.
34. Explain what the scan and request prove.
35. Submit under `STO/sessions/session-02/assignments/assignment-2.2/p<PP>/` using [the shared submission steps](../README.md#save-and-submit-in-your-fork).

## Evidence files

| Name | Contents |
| --- | --- |
| `s02-t02-p<PP>-lux.log` | Address and five paired light levels |
| `s02-t02-p<PP>-nack.log` | The 0x23 scan and 0x5C fault |
| `s02-t02-p<PP>-comparison.svg` or `.png` | Scatter plot of the five points |
| `s02-t02-p<PP>-results.md` | Settings, anchors, comparison and NACK diagnosis |
| `s02-t02-p<PP>-setup.jpg` or `.png` | Setup and pair number |

Use the [shared photo rule](../README.md#save-and-submit-in-your-fork) for your photo.

## Done when

- [ ] Mode and interval follow P and the reference voltages appear.
- [ ] An original log contains five paired readings.
- [ ] A labelled scatter plot and explanation compare index with lux.
- [ ] The original NACK log and explanation distinguish no reply from a valid zero.
- [ ] The setup photo and original logs appear in the pair folder.
