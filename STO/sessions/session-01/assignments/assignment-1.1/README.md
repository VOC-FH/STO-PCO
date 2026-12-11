# Assignment 1.1 · Give your program its own signature

**Deadline.** Fri, 18 Dec 2026, 23:59 (Europe/Vienna).

**Goal.** Prove that your firmware runs using your blink code and timestamps from Exercise 1.1.

1. Use `STO/sessions/session-01/assignments/assignment-1.1/p<PP>/` in your pair’s fork.
2. Use your own pair number in the folder and file names; the examples use pair 03.
3. Follow the [shared submission steps](../README.md#save-and-submit-in-your-fork).

## Files to submit

| Evidence | Format | Example filename |
| --- | --- | --- |
| Modified Blink source | `.cpp` or `.ino` | `s01-t01-p03-blink.cpp` |
| Raw serial capture from reset | `.log` or `.txt` | `s01-t01-p03-blink.log` |
| Predicted and measured periods, with your explanation | `.md`, `.txt` or `.pdf` | `s01-t01-p03-results.md` |
| Setup photo | `.jpg` or `.png` | `s01-t01-p03-setup.jpg` |

Take the setup photo as in the [shared submission steps](../README.md#save-and-submit-in-your-fork).

## What to include in your results

**Goal.** Show how the measured timing compares with the prediction.

1. Save at least four complete groups after the start message.
2. Subtract the first ON timestamp of each group from the first ON in the next group.

   → Expect: At least three measured periods.

3. Report the prediction, each measured period and its difference in milliseconds.
4. Explain in two sentences why a blink pattern proves which program runs more clearly than a steady light.

## Done when

- [ ] Your log includes the start message `E01 pair <P> version <N>`, using your own numbers.
- [ ] Each of the three or more measured periods agrees with your prediction within ±10 ms.
