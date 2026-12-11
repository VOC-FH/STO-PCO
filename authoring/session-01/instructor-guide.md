# Session 1 · Teaching guide

Session 1 met Tuesday, 1 December 2026, 13:00–16:15 (four units) and continued Friday, 11 December 2026, 09:40–12:05 (three units, held). Together these appointments give 315 teaching minutes, with breaks and closeout scheduled separately. Project the [Session 1 deck](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/sessions/session-01/session-01.pdf). Teach the four topics together, take the break, then start the exercises. Pairs take the kit home for assignments and bring it back to Session 2.

[Board sources and teaching notes](board-reference.md) record the asset provenance and what to verify on the classroom board.

## Soft classroom budget

| Time | Minutes | Focus |
| --- | ---: | --- |
| 13:00–13:08 | 8 | Introductions, course example, kit and home-checklist check |
| 13:08–13:23 | 15 | Topic 1.1 · Firmware identity and blink timing |
| 13:23–13:39 | 16 | Topic 1.2 · LED loop, divider and load |
| 13:39–13:55 | 16 | Topic 1.3 · RC response, crossing and sampling |
| 13:55–14:10 | 15 | Topic 1.4 · Pull-up, contact bounce and thresholds |
| 14:10–14:25 | 15 | Break |
| 14:25–14:35 | 10 | Before you start · Tool controls, bench and serial capture |
| 14:35–14:54 | 19 | Exercise 1.1 · Compare versions, repair baud and evaluate the log |
| 14:54–15:18 | 24 | Exercise 1.2 · LED loop, divider, ADC and report timing |
| 15:18–15:41 | 23 | Exercise 1.3 · Capture, plot, estimate τ and vary sampling and resistance |
| 15:41–16:07 | 26 | Exercise 1.4 · Levels, edge dump, acceptance and blocking |
| 16:07–16:15 | 8 | Preview Assignments 1.1–1.4, check evidence and hand out kits for home |

Give pairs the core path first. Fast pairs can try a starred comparison
or the hardware demo. In the practical block both partners show the board
and port, upload and demonstrate a predicted change. Students keep the ungraded
notebook at `STO/sessions/session-01/notebook/README.md` on their own computer.
Git ignores this folder. Check readings with units, RC captures and plots, and
the edge dump locally during class. For marking, use the evidence copied to
each graded assignment folder.
Mark missing trials or live checks Pending.

## Run sheet

Send the home checklist before class. Students install the main VS Code/
PlatformIO route or the Arduino IDE alternative, Python and Git, fork and clone,
check origin and build Blink at home.
[Toolchain and serial capture guide](../../STO/sessions/session-01/setup.md).

Assign pair numbers P = 1, 2, 3, … in class and record the pair roster.
Pairs use their number for the changes, setup photo, folder and file names.
Have each pair agree on the fork that will contain all four assignments.

### Theory before the break

- **Topic 1.1 (pp. 16–20).** Tell the buoy story. Use the board photo and
  build chain to distinguish compiling, uploading and monitoring. Calculate
  the blink period and ask what a steady light can prove.
- **Topic 1.2 (pp. 21–25).** Bridge from the on-board resistor to the plant
  monitor. Calculate the series resistor, voltage drops and loop residual.
  Contrast the unloaded and loaded divider from their branch currents.
- **Topic 1.3 (pp. 26–30).** Use the greenhouse story to distinguish a
  low-pass filter from sampling. Explain aliasing and why software averaging
  needs several samples per flicker period and whole-period windows. Use the
  ten-samples-per-time-constant guide to record the curve shape. Work the
  nominal time constant, charge crossing, discharge crossing and settling time.
- **Topic 1.4 (pp. 31–35).** Map ghost presses, doubles and misses to their
  causes. Draw the paths for floating and pulled-up inputs, then illustrate
  bounce, switching thresholds and non-blocking timing.

### Exercises after the break

- **Before you start (pp. 37–44).** Check a completed build with USB
  unplugged. Tour both editors' build, upload and monitor controls. Put the
  ESP32 beside one breadboard and identify the rail leads, meter sockets and
  typical pin assignments. Demonstrate how to find the saved serial file.
  Keep the system terminal route optional.
- **Exercise 1.1 (pp. 45–50).** Keep the version 1 banner from the workflow, then
  change VERSION to 3, upload and count the groups. Break and restore the baud
  setting and compare timestamps. The course board has an owner-confirmed
  GPIO2 LED. Use the GPIO23 fallback for other boards without it.
- **Exercise 1.2 (pp. 51–58).** Unplug before each wiring change. Measure the
  three LED voltages, compute current and check the loop residual. Wire the
  divider, compare the ADC with the meter and vary REPORT_MS and R2 separately.
  If time allows, compare the meter's display with a blinking LED.
- **Exercise 1.3 (pp. 59–67).** Verify capacitor polarity and shared GND.
  Measure the 3V3 rail as the HIGH drive estimate before recording. Capture
  both phases, check capacitor endpoints for clipping, plot and bracket the
  charge crossing. Change SAMPLE_MS to 200, then
  after discharge and USB removal swap to 22 kΩ, restore 20 ms and use a 12 s
  phase. Check whether sample spacing or physical lag changed.
- **Exercise 1.4 (pp. 68–79).** Compare floating, external and internal pull-ups.
  Restore the external pull-up, arm raw capture and save ten presses to
  edges.txt. Compare acceptance windows of 20, 2 and 200 ms and contrast
  BLOCKING_LED true and false. Leave the 20 ms setting and blocking off.
  If the physical fixture has been rehearsed, compare the Schmitt model
  with an e04-edges capture. In your demonstration copy, set `INPUT_PIN`
  to 33 and connect the fixture output to GPIO33 with shared GND.
  Use a and d for the same ten-press comparison.

### Assignments at home

Use How to submit (p. 77) to confirm the submission fork, assignment folder,
deadline and file naming. Preview the
P-derived pulse pattern for Assignment 1.1, the shared ground and separate
strips for Assignment 1.2, the odd/even resistor network for Assignment 1.3,
and the accepted-press and report branches for Assignment 1.4. Hand out one
complete kit per pair, record it against P and ask both partners to check it
against Parts per pair. Collect the kits at Session 2.

## Prepare each pair's kit

- One AZ-Delivery ESP32 Dev Kit C V2 / USB-C with soldered headers, one data-capable cable, a suitable laptop and a hub or adapter if required.
- One breadboard with numbered rows, 20 male–male and 10 male–female jumpers, one red LED and one breadboard-fit normally open push-button. Place the board beside the breadboard on a non-conductive surface.
- One 330 Ω, two 10 kΩ and one 22 kΩ resistor. Reuse the LED and passives between blocks.
- One 100 µF electrolytic rated at least 6.3 V, one DC multimeter with probes
  and access to a smartphone or camera. Disconnect USB for wiring and discharge
  through R before rebuilding.
- PlatformIO with Espressif32 6.4.0 (Arduino framework), Git, a cloned fork, serial capture, Python 3 and an SVG viewer. The Arduino IDE alternative uses Arduino-ESP32 2.0.11, ESP32 Dev Module and 4 MB flash. Monitor at 115200 baud.

### Parts used in tutorials and assignments

| Parts per pair | Tutorial use | Assignment use |
| --- | --- | --- |
| ESP32, data cable, laptop | All topics | All four assignments |
| Breadboards and jumpers | Wiring and probe access in Exercises 1.1–1.4 | Use separate strips for both circuits in Assignment 1.2. Assignment 1.3 and Assignment 1.4 reuse the strips. Assignment 1.1 uses USB only unless the LED fallback is needed. Assignments 1.2–1.4 use four M–F jumpers each, including the two rail leads. |
| Multimeter and probes | LED, divider, RC drive and button continuity | Assignment 1.2 measures both circuits in succession. Assignment 1.3 measures the 3V3 rail as the HIGH drive estimate. |
| One red LED and one 330 Ω resistor | Exercise 1.1 fallback, Exercise 1.2 LED loop and Exercise 1.4 heartbeat | Assignment 1.1 fallback if needed. Assignment 1.2 LED loop alongside the divider. Assignment 1.4 LED alongside the button. |
| One 22 kΩ and two 10 kΩ resistors | Exercise 1.2 divider, Exercise 1.3 timing and Exercise 1.4 pull-up | Assignment 1.2 uses 22 kΩ and one 10 kΩ with the LED loop. Assignment 1.3 uses two 10 kΩ at once, in series or in parallel. Assignment 1.4 uses one 10 kΩ pull-up. |
| One 100 µF capacitor | Exercise 1.3 RC response | Assignment 1.3 with either resistor arrangement |
| One normally open push-button | Exercise 1.4 input and edge capture | Assignment 1.4 button and pull-up on GPIO32, plus LED and 330 Ω on GPIO23 |
| Smartphone or camera | Available at the bench | One setup photo for each of Assignments 1.1–1.4, with the paper pair-number note in view |

### Marking checklist

For every assignment, check the pair number, named files, raw serial output
and the real setup photo with the paper note. Use **Complete** when the
evidence and explanation meet the checklist, **Needs correction** when the
pair needs to revise them, and **Pending** if a run or evidence is missing.

- **Assignment 1.1.** Start message includes the correct P and version. Check the source
  changes, two-sentence explanation and three or more measured periods. The
  measured period is within ±10 ms of the prediction.
- **Assignment 1.2.** Both tables have units. Check the swapped resistor values and
  prediction from the measured supply, LED current and resistor power, ADC
  difference and the new timestamps. The report interval matches REPORT_MS.
  The magnitude of the loop residual is below 0.1 V or has an explanation.
- **Assignment 1.3.** The SVG contains charge and discharge. Check the resistor arrangement,
  sample and phase justifications, bracketing points and calculation. Measured τ
  is within ±20% of the prediction. The pair marks clipping and discusses part
  tolerance and sample spacing.
- **Assignment 1.4.** The raw edge dump shows bounce. The modified program toggles the LED
  per accepted press and logs ten counts for ten presses, with the P-derived
  alive interval maintained during the trial. Check that there is no
  delay() in loop() and that the table addresses all three problems.

## Find the submitted assignments

1. Open the [course repository's fork list](https://github.com/VOC-FH/STO-PCO/forks).
   On each fork's default branch, open `STO/sessions/session-01/assignments/`.
2. Open each numbered assignment folder and identify the pair by P in its
   `p<PP>/` subfolder and evidence file names.
   If both partners have forks, count the one with their assignment files under
   `STO/sessions/session-01/assignments/`. The starter README alone carries no evidence.
3. Review `assignment-1.1/` through `assignment-1.4/` against the **Done when**
   criteria above. Match the setup photo to P. All four assignments are due
   Fri, 18 Dec 2026, 23:59 (Europe/Vienna).

The [Session 1 submission guide](../../STO/sessions/session-01/assignments/README.md)
shows the evidence folders students use.

## Instructor bench and rehearsal

Reserve the 3.3 V SN74LVC1G17DBV breakout for the optional demonstration. Use a 10 kΩ pull-up, 1 kΩ series discharge resistor, 1 µF filter and 100 nF local bypass. Confirm the breakout mapping (2 A, 4 Y, 5 VCC, 3 GND, 1 NC), supply, common return and output to GPIO33. Bring a scope/probes if available.

Verify uploads, cable and port selection on the actual laptops. Check that the female jumper sockets seat securely on the board pins and that one rail segment works for each supply return. Confirm the chosen push-button orientation and intact rail paths. Measure GPIO HIGH, LED forward drop and drive current against the part rating. Establish meter/ADC agreement tolerance, usable ADC range, RC crossing spread, capture cadence and clipping with both resistors. Rehearse the ten-press trials and short taps across all three windows and blocking modes. Check the fixture stock, actual Schmitt thresholds and press/release margins. Time the core path, role changes and live checks with the intended pair count. All bench values and teaching timings remain rehearsal items.
Rehearse the three-period ±10 ms check, the 0.1 V loop residual and ADC
difference, both ±20% RC crossings, and ten full presses with a visible
bounce capture and uninterrupted serial heartbeat. Confirm each pair can
photograph its wiring and paper note.

## Software verification

All seven exercise starters compile with PlatformIO Core 6.2.0.post1
and Arduino CLI 1.6.0 using Arduino-ESP32 2.0.11 for ESP32 Dev Module.
The packaged Arduino sketch and PlatformIO source are byte-identical to
the canonical program for each exercise. Run `make code` to regenerate
the student files and ZIP, `make check-logic` for the debounce host tests
including timer rollover, and `make format-check` for the source-format check.
The slide build and serial-data plotting checks are software verification.
Bench measurements and timed classroom runs remain in the rehearsal list.
