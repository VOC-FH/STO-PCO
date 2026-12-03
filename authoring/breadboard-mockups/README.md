# Breadboard mock-ups

[PDF booklet](breadboard-mockups.pdf) · 19 standalone drawings

Source page numbers refer to the Session 1 and Session 2 PDFs at `571420a`. The mock-ups show selected rows and labelled header pins. Unspecified holes illustrate a valid placement on the stated strip.

| Session | Source page | Standalone PNG |
| --- | ---: | --- |
| 1 | 42 | [Powered bench and GPIO example](drawings/s1-p42.png) |
| 1 | 43 | [Continuity across the strips](drawings/s1-p43.png) |
| 1 | 52 | [Series resistor and LED](drawings/s1-p52.png) |
| 1 | 53 | [LED circuit with meter probes](drawings/s1-p53.png) |
| 1 | 54 | [Blinking LED circuit](drawings/s1-p54.png) |
| 1 | 55 | [Two-resistor divider](drawings/s1-p55.png) |
| 1 | 60 | [Charging and discharging a capacitor](drawings/s1-p60.png) |
| 1 | 69 | [Button with a floating input](drawings/s1-p69.png) |
| 1 | 71 | [Button with an external pull-up](drawings/s1-p71.png) |
| 1 | 74 | [Button and heartbeat LED](drawings/s1-p74.png) |
| 1 | 94 | [Continuity troubleshooting](drawings/s1-p94.png) |
| 2 | 39 | [Session 2 bench layout](drawings/s2-p39.png) |
| 2 | 41 | [LDR divider and filter](drawings/s2-p41.png) |
| 2 | 45 | [Trimmer voltage reference](drawings/s2-p45.png) |
| 2 | 49 | [DAC driving a red LED](drawings/s2-p49.png) |
| 2 | 51 | [DAC-to-ADC meter route](drawings/s2-p51.png) |
| 2 | 56 | [GY-302 I2C wiring](drawings/s2-p56.png) |
| 2 | 67 | [RC522 power and SPI wiring](drawings/s2-p67.png) |
| 2 | 73 | [GT-U7 and UART loopback](drawings/s2-p73.png) |

## Review galleries

- **[Session 1 bench, LED and voltage divider](gallery-1.png)** for the setup, continuity and LED exercises.
- **[Session 1 RC circuit and button wiring](gallery-2.png)** for capacitor charging, button inputs and troubleshooting.
- **[Session 2 bench, divider, trimmer and DAC LED](gallery-3.png)** for analogue measurement and output.
- **[Session 2 ADC self-test, I2C, SPI and UART](gallery-4.png)** for the test loop and module connections.

## Source and fit proofs

Use **[draw.py](draw.py)** to regenerate the CircuitikZ source for the booklet.
Copy it to a scratch build directory, run `python3 draw.py` there and compile
the generated `mockups.tex` with `pdflatex`.

The first LDR mock-up is archived separately as
[PDF](original/ldr-breadboard-mockup.pdf),
[PNG](original/ldr-breadboard-mockup.png) and
[editable CircuitikZ source](original/breadboard.tex).

The unscaled tests show clipping in the existing slide layouts.
See [Session 1, page 52](fit-proofs/session-01-p52-unscaled.png) and
[Session 2, page 41](fit-proofs/session-02-p41-unscaled.png).
Both tests were rendered in scratch. These figures are design artifacts.
