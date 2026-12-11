# Assignment 1.4 – Counter you can trust, pair 04

## Settings
- Button on GPIO32 with an external 10 kΩ pull-up to 3V3; the button connects GPIO32 to GND when pressed.
- LED on GPIO23 through 330 Ω.
- STABLE_MS = 20 ms (unchanged).
- **ALIVE_MS = 1000 + 100 × 4 = 1400 ms**, replacing LED_HALF_MS and BLOCKING_LED.
- A `delay(3000)` at the start of `setup()` lets the serial monitor capture the header line. It runs once before `loop()` starts; `loop()` itself contains no `delay()`.

## Edge dump (e04-edges)
`s01-t04-p04-edges.log` contains two runs of ten presses each, with the falling-edge count, overflow flag and microsecond timestamps.

| Run | Presses | falling_edges | overflow |
|---|---|---|---|
| 1 | 10 | 10 | 0 |
| 2 (fast, light presses) | 10 | 13 | 0 |

In run 1 every press produced exactly one falling edge (no bounce). In run 2 the three extra edges are 179 ms, 187 ms and 205 ms after the previous edge. Contact bounce normally lasts only microseconds to a few milliseconds, so these gaps are much more likely to be quick extra presses than bounce.

**Bounce evidence: Pending.** Neither dump shows usable contact bounce with this button. Both dumps are included as required; we will repeat the capture in Session 2 (for example with the internal pull-up only or a different button).

## Counter log (modified e04-debounce)
- Ten presses between t = 10.4 s and 34.5 s produced counts **1 to 10**, one count per press (each press shows one `0` line and one `1` line).
- Four further test presses afterwards (t = 57.9–60.7 s) produced counts 11 to 14, again one count per press.
- **Alive interval:** consecutive `alive` timestamps differ by exactly **1400 ms** throughout the log (e.g. 4419 → 5819 → 7219 … 71619), including while the button was being pressed (10019 → 11419 → 12819 → 14219 → 15619). The program stayed responsive.
- **LED:** the LED toggled once per accepted press (on, off, on, …), and did not blink by itself.

## Problems and fixes

| Problem | What happens | Fix (hardware / software) |
|---|---|---|
| Ghost presses | A floating or noisy input reads LOW without a press, so the counter increases on its own. | **Hardware:** external 10 kΩ pull-up to 3V3 gives the input a defined HIGH level when the button is released. **Software:** a level is only accepted after it has been stable for STABLE_MS = 20 ms, so short noise spikes are ignored. |
| Double counts | Contact bounce produces several HIGH→LOW transitions within milliseconds of one press. | **Software debounce:** the new level becomes `accepted` only after it stays unchanged for 20 ms, and the counter only increments on an accepted transition to LOW. Bounce shorter than 20 ms never reaches `accepted`. |
| Missed presses | The original heartbeat used a blocking `delay(LED_HALF_MS)`, so `loop()` stopped reading the button and short presses were lost. | **Software:** replaced the blocking heartbeat with a `millis()` elapsed-time test (`now - lastAlive >= ALIVE_MS`). `lastAlive` is kept outside `loop()` and updated only when a report is due, so `loop()` never blocks and every press is read. |

## Code changes (edited bottom-up)
1. Saved the two LED statements from the heartbeat block.
2. Replaced the heartbeat block with the `alive` report using the elapsed-time test.
3. Pasted the LED statements into the accepted-LOW branch, so the LED flips only on an accepted press.
4. Replaced LED_HALF_MS and BLOCKING_LED with ALIVE_MS = 1400 ms.