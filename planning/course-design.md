# Course design

## Agreed purpose

STO prepares students for PCO through short ESP32 and network experiments. PCO
uses those independently learned concepts to create a complete meaningful system.
PCO has the same contact-time budget in which the water-hyacinth project was
completed. Its ambition is a complete project comparable to that precedent.

The PCO project remains open and can change later. The
[example project brief](project-brief.md) illustrates a coherent system and acceptance
criteria. Environmental, energy, and interactive examples motivate shared technical
foundations without making STO depend on a fixed project or cumulative application.

STO uses 22 units (990 minutes) over seven appointments. Session 1 spans
the first two appointments. See the [STO schedule](special-topics.md) for
dates, teaching blocks and deadlines.

## Learning outcomes

After STO, a student can:

1. Read a simple circuit, estimate elementary electrical quantities, and check
   supply and signal compatibility before connecting an ESP32.
2. Acquire and interpret analog and digital measurements, including units,
   calibration, noise, and invalid readings.
3. Connect GPIO, I2C, SPI, and UART peripherals and investigate common failures.
4. Explain and inspect Wi-Fi/IP communication, HTTP, MQTT, TLS, and LoRaWAN paths.
5. Modify a small event-driven SNode.C service and follow observations into storage
   and a live SSE browser view; query stored history over HTTP.
6. Control a low-voltage load, measure energy implications, and compare design choices.
7. Implement read and command tools using the SNode.C MCP module and justify a conclusion using the returned device evidence. BLE is optional independent practice.

After PCO, a student can:

1. Translate a stakeholder problem into measurable requirements and a system design.
2. Select technologies on evidence and implement compatible subsystem interfaces.
3. Integrate sensing, actuation, communication, services, persistence, and interaction.
4. Make data meaning, device health, action outcomes, and failures understandable.
5. Evaluate the complete system, including energy demand and operation under faults.
6. Contribute to shared integration and hand over reproducible work and evidence.

## From system demand to preparation

| PCO demand | STO preparation | Where applied in PCO |
| --- | --- | --- |
| Electrically compatible devices | E02 circuits; E03 RC; E05 analog input | Sessions 1-2: wiring and power design |
| Useful environmental observations | E05 conversion/calibration; E06 I2C; E07a SPI; E07b UART | Sessions 2, 4: trustworthy observations |
| Concurrent sensing and interaction | E04 timing; E09 event-driven services | Sessions 2, 4, 6: responsive device and service behaviour |
| Distributed connectivity | E08 IP; E14 LoRa; E15 LoRaWAN; E16 TTN integration | Session 3: operational communication paths |
| Shared data and control meaning | E11 MQTT; E12 delivery and reported state | Sessions 3-6: telemetry, commands, and action outcomes |
| Historical and current views | E09 HTTP; E10 HTTP history and live SSE; E20 MCP measurement tools | Sessions 4-5: application and persistence |
| Controlled access | E13 TLS, identity, permissions | Session 6: secure integrated operation |
| Physical response | E04 GPIO; E17 switching/PWM/local rules | Sessions 2, 6: device behaviour and domain logic |
| Energy-aware operation | E03 RC; E18 power and sleep | Sessions 2, 7: power design and comparative evaluation |
| Evidence-based selection | E21 bounded MCP commands and design transfer; optional E19 BLE | Sessions 1, 7-9: decisions, evaluation, and explanation |

Experiment definitions are maintained in [experiment cards](experiment-cards.md).
Students encounter the core interfaces in STO; the final project need not use every
interface or wireless technology. BLE is an additional interaction perspective,
not a mandatory layer in the PCO architecture.

## Teaching method and depth

The ESP32 is the central experimental platform. For every electronics concept,
connect the circuit to an MCU task: drive an output, acquire a signal, configure a
peripheral, investigate timing, or change power behaviour. Each student modifies
code and relates the observed result to the circuit. A passive bench experiment
alone does not meet the STO learning objective.

For example, Ohm's law explains the ESP32-driven LED circuit; the divider becomes
an ADC input; RC response becomes timestamped MCU acquisition; pull-ups become
input-mode tests; bounce and blocking become event-count and response-time tests.
Meters and analyzers provide independent checks of what the MCU reports.

STO works in pairs, with wiring, programming, and observation roles exchanged.
Each experiment begins from a known working example, has one purposeful change,
and ends with a measured result or a diagnosed fault. Instructor preparation
must keep setup and account administration out of the experiment time.

The standard 45-minute unit is 10 minutes of explanation, 25 minutes of practical
work, and 10 minutes of interpretation. The electronics recap has only about
20-25 minutes of theory across its two units; most of those units are hands-on.
SPI/UART and BLE receive introductory depth. Each experiment names a specific code
change and the resulting evidence. Students modify application examples;
they do not implement protocol stacks, database engines, or device drivers.

PCO uses four units per session. Start each session with a short integration review,
then work in parallel where dependencies permit. The schedule identifies the main
teaching and review focus, not exclusive work reservations for particular roles.
Keep a shared interface description, integrate early, and show physical evidence.

The design invariant is that every observation and reported action has a clear
physical meaning, source, and freshness. Requested actions and observed device
state are distinct facts; each has one clear owner. Lost connectivity or power
has an explicit effect on local behaviour and on what users see.

## Boundaries

- No mandatory full-system homework project is added to STO.
- PCO contact time is used for project work and evaluation, not first exposure to
  every prerequisite technology.
- PCO dates, student count, team count, and grading regulations remain open.
- C/C++, command-line use, and basic web programming are assumed entry skills;
  confirm them before finalizing starter material.
- Documentation, demonstrations, and evidence are produced during the scheduled
  work. Any additional independent-study requirement must be stated separately.
