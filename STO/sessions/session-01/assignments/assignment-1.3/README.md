# Assignment 1.3 · Predict and measure your own time constant

**Deadline.** Fri, 18 Dec 2026, 23:59 (Europe/Vienna).

**Goal.** Separate τ from the sampling interval by modifying Exercise 1.3.

1. Use `STO/sessions/session-01/assignments/assignment-1.3/p<PP>/` in your pair’s fork.
2. Use your own pair number in the folder and file names; the examples use pair 03.
3. Follow the [shared submission steps](../README.md#save-and-submit-in-your-fork).

## Files to submit

| Evidence | Format | Example filename |
| --- | --- | --- |
| Raw charge and discharge capture | `.csv`, `.log` or `.txt` | `s01-t03-p03-rc.csv` |
| Plot of both phases | `.svg` | `s01-t03-p03-rc.svg` |
| Time-constant calculation and explanation | `.md`, `.txt` or `.pdf` | `s01-t03-p03-results.md` |
| Setup photo | `.jpg` or `.png` | `s01-t03-p03-setup.jpg` |

Take the setup photo as in the [shared submission steps](../README.md#save-and-submit-in-your-fork).

## What to include in your results

**Goal.** Make the estimate of τ reproducible from your data.

1. Plug in USB before capture.
2. Set DC volts.
3. Measure the 3V3 rail.
   - a. Put red on the + rail.
   - b. Put black on the − rail.
4. Use the measured voltage for the HIGH drive voltage.
5. Record that voltage and your predicted time constant.
6. Find the two consecutive phase 1 samples that bracket 63.2% of the measured voltage, using matching units.

   ✗ If not:
   - a. Check your units and clipping.
   - b. Repeat the run.
   - c. Keep the log and describe what prevented the measurement if it remains incomplete.
7. Use the sample's timestamp directly if it equals the target.
8. Divide target minus lower voltage by upper minus lower voltage if neither sample equals the target.
9. Multiply that fraction by the time between the samples.
10. Add the result to the first timestamp to estimate τ.
11. Calculate the deviation as 100 × (measured − predicted) / predicted.
12. Mark clipped samples.
13. Explain the effects of component tolerance and sample spacing.

## Done when

- [ ] Your SVG shows charge and discharge.
- [ ] The measured τ is within ±20% of your prediction.
- [ ] You justify your choice of `SAMPLE_MS`.
- [ ] You justify your choice of `PHASE_MS`.
