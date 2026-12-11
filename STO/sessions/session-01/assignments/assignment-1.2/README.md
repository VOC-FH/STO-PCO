# Assignment 1.2 · Swap the divider and check the energy budget

**Deadline.** Fri, 18 Dec 2026, 23:59 (Europe/Vienna).

**Goal.** Calculate values first, then compare them with your meter and ESP32 as in Exercise 1.2.

1. Use `STO/sessions/session-01/assignments/assignment-1.2/p<PP>/` in your pair’s fork.
2. Use your own pair number in the folder and file names; the examples use pair 03.
3. Follow the [shared submission steps](../README.md#save-and-submit-in-your-fork).

## Files to submit

| Evidence | Format | Example filename |
| --- | --- | --- |
| Raw divider capture at the new `REPORT_MS` interval | `.log` or `.txt` | `s01-t02-p03-divider.log` |
| Divider and LED results tables, with your explanations | `.md`, `.txt` or `.pdf` | `s01-t02-p03-results.md` |
| Setup photo | `.jpg` or `.png` | `s01-t02-p03-setup.jpg` |

Take the setup photo as in the [shared submission steps](../README.md#save-and-submit-in-your-fork).

## What to include in your results

**Goal.** Show the comparison for both circuits.

1. Use predicted, meter and ADC columns in both tables.
2. Record the measured 3V3 supply in the divider table.
3. Record the predicted and observed tap voltages.
4. Record the GPIO, resistor and LED voltages for the LED loop.
5. Record the LED current and resistor power.
6. Mark values measured only with the meter or calculated from it.
7. Explain the ADC–meter difference and the loop residual in matching voltage units.

   ✗ If not: If the ADC and meter differ greatly:
   - a. Check the side of row 15.
   - b. Check the shared minus rail.

## Done when

- [ ] Both tables are complete.
- [ ] Both tables give units.
- [ ] Consecutive log timestamps match your `REPORT_MS`.
- [ ] The magnitude of the loop residual is below 0.1 V or you explain the difference.
