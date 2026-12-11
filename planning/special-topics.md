# Special Topic in Interactive Media: six-session plan

Budget: 22 units of 45 minutes, 990 minutes total (16 h 30 min). Breaks are additional.
Six sessions run across seven appointments. Session 1 spans four units on
1 December and three units on 11 December. Sessions 2–6 have three units each.

Each unit links by ID to an independent [experiment card](experiment-cards.md).
The v2 sessions group theory before the break, then run independent practical
blocks. The core work aims to occupy about 70% of each block. Optional ☀
work uses the remaining time. Later sessions retain their card-level budgets
until their v2 timetable is set.

Pairs rotate the builder and coder roles, keep ungraded notes locally and complete
the graded assignments at home with the kit. Each partner shows the board and
port, uploads and demonstrates a predicted change in class.

The ESP32 is the heart of the course. Every circuit concept has a corresponding
MCU code task, and every experiment includes a purposeful code change. Meters and
network tools help verify the device's behaviour rather than replace MCU work.

Session 1 uses one teaching deck and a local notebook across both appointments. Session 2 material is available. Sessions 3–6 are planned.

<a id="sto-session-01"></a>

## Session 1 - Physical circuits and ESP32 behaviour

Tue, 1 Dec 2026, 13:00–16:15. Continued Fri, 11 Dec 2026, 09:40–12:05 (held).
Assignments 1.1–1.4 are due Fri, 18 Dec 2026, 23:59 (Europe/Vienna).

**[Session deck format v2](session-format-v2.md)** — Follow the theory, exercises and assignments sequence and the assigned figures. The [instructor guide](../authoring/session-01/instructor-guide.md) gives the soft classroom budget.

Purpose: establish the development workflow, recap only the electronics needed for
the experiments, and connect circuit behaviour to observable program behaviour.
Materials: ESP32 kit, breadboard, meter, LED/button, resistors, capacitor, USB cable.

| Unit | Minutes | Experiment | Explanation and practical work | Exit evidence |
| --- | --- | --- | --- | --- |
| 1.1 | 45 | E01 | 10: motivate the two-course progression and inspect the actual board. 25: flash, change LED timing, and inspect serial output. 10: explain the flash/run/observe path. | Each pair modifies and observes a running program. |
| 1.2 | 45 | E02 | 10: Ohm, Kirchhoff, resistor networks, voltage levels, common ground. 25: drive an LED from ESP32 code, read a divider with the ADC, change the reporting interval, and cross-check with a meter. 10: reconcile predictions and device observations. | Calculations, circuit sketch, modified code, and measured/printed values. |
| 1.3 | 45 | E03 | 12: capacitance, RC charging/discharging curves, and the time constant. 23: acquire a timestamped RC curve with the ESP32, modify sampling interval, and compare a changed R or C. 10: explain circuit response and sampling effects. | Modified acquisition code, labelled curves, and correct distinction between physical and sampling changes. |
| 1.4 | 45 | E04 | 10: GPIO inputs, pull-ups, bounce, RC filtering and hysteresis, and nonblocking acceptance. 25: compare a raw button and software debounce, with an optional instructor RC/Schmitt demo; change the stable-time setting. 10: explain counts, delay, and timing limits using the supplied traces. | Code changes, circuit explanation, and raw-edge vs. accepted-press comparison. |

Use the [course lecture introduction](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/introduction/course-overview.pdf) for the two-course motivation within the first unit's introduction. Its session summaries provide course reference material within the existing budget.

Electronics theory in 1.2-1.3 totals approximately 20-25 minutes. Acquisition code in
E03 is supplied; understanding the ADC implementation belongs to session 2.
Close by asking students to distinguish a wiring fault, a program fault, and an
unexpected but physically plausible circuit response.

<a id="sto-session-02"></a>

## Session 2 - Sensor interfaces and trustworthy measurements

Running question: Can we trust this reading? Follow the greenhouse through
ADC calibration and DAC control of a dimmable light. Compare the ADC reading
with a digital lux sensor. Use the museum
badge reader for SPI and the buoy's GT-U7 for UART. The
[parts list](parts-session-02.md) gives the per-pair kit and delivery fallback.

| Time, Tue 15 Dec 2026 | Work | Evidence |
| --- | --- | --- |
| 13:00–13:45 | Recap and Topics 2.1–2.4 | Compare ADC measurement and DAC control, then separate reading quality from link quality. |
| 13:45–13:50 | Break | |
| 13:50–14:20 | Exercise 2.1, E05 | Meter comparison, calibrated LDR index and averaging window. Optional DAC dimming and ADC self-test. |
| 14:20–14:45 | Exercise 2.2, E06 | Address scan, two light levels, wrong-address NACK and recovery. Optional pull-up resistance measurement. |
| 14:45–15:00 | Exercise 2.3, E07a | RC522 VersionReg and course tag UID. |
| 15:00–15:15 | Exercise 2.4, E07b | GT-U7 or loopback at correct and mismatched receive rates, then restored reception. |
| 15:15–15:25 | Live check and wrap-up | Demonstrations by both partners and the home handoff. |

Unit 2.3 keeps its 45 minutes. The short SPI and UART topics share about
15 minutes of the afternoon theory block. Each has a 15-minute exercise.

The schedule includes 135 teaching minutes, five minutes of break and five
minutes of course closeout within the final slot. Use the one-board UART loopback
if the GPS fixture fails. The RC522 starter pins MFRC522 1.4.12. Use one shared
oscilloscope station for optional signal checks. Assignments 2.1–2.4 are due
Fri 8 Jan 2027, 23:59 (Europe/Vienna) and use only the take-home kit.
Assignment 2.1 includes a DAC load measurement with the extra fixed 1 kΩ resistor.

<a id="sto-session-03"></a>

## Session 3 - Networks, services, and data presentation

Thu, 14 Jan 2027, 09:40–12:05.
Planning deadline: Thu, 21 Jan 2027, 23:59 (Europe/Vienna).

Purpose: trace an observation from an ESP32 through a network service into history
and a browser, while keeping each experiment independently runnable.
Materials: local Wi-Fi/router, prepared host, capture tools, SNode.C examples,
database and browser example. Each card has its own fixture and starting state.

| Unit | Minutes | Experiment | Explanation and practical work | Exit evidence |
| --- | --- | --- | --- | --- |
| 3.1 | 45 | E08 | 10: addresses, subnet, gateway, DNS, ports, UDP datagrams, TCP byte streams. 25: inspect connection details and run two prepared exchanges; introduce a bad endpoint. 10: locate the fault. | Annotated communication path and diagnosis. |
| 3.2 | 45 | E09 | 10: HTTP requests/responses, JSON, event-driven service behaviour. 25: use a command-line client, modify a minimal SNode.C route, and post an ESP32 observation. 10: explain status and response behaviour. | A physical observation reaches an inspected endpoint. |
| 3.3 | 45 | E10 | 7: compare polling and SSE. 18: post a physical change, alter the ESP32 interval and follow one event into history and the browser. 12: interrupt the stream, pause the node and reconnect. 8: query history and explain age. | Matching observation ID in HTTP history and SSE, event framing, and evidence of a connected browser with stale data. |

This introduces services and data flow. Building SNode.C from source, learning a
second backend framework, and designing a complete database are outside this unit.

<a id="sto-session-04"></a>

## Session 4 - Messaging, observed state, and trusted connections

Tue, 19 Jan 2027, 13:00–15:25.
Planning deadline: Tue, 26 Jan 2027, 23:59 (Europe/Vienna).

Purpose: understand messaging semantics and distinguish delivery, physical effects,
encryption, identity, and permissions.
Materials: prepared MQTT/MQTTSuite service, command-line clients, ESP32 examples,
test certificates, separate credentials and topic permissions.

| Unit | Minutes | Experiment | Explanation and practical work | Exit evidence |
| --- | --- | --- | --- | --- |
| 4.1 | 45 | E11 | 10: broker-mediated publish/subscribe and payload meaning. 25: subscribe with multiple clients, publish from an ESP32, and try wildcard filters. 10: explain producer/consumer independence. | Two independent consumers interpret the same observation. |
| 4.2 | 45 | E12 | 10: selected QoS semantics, retained observations, Last Will, command versus reported state. 25: issue a command and interrupt/reconnect a node using supplied fault controls. 10: inspect what the evidence proves. | Students distinguish delivery, execution, observed state, and availability. |
| 4.3 | 45 | E13 | 10: TLS verification, authentication, authorization. 25: compare allowed access, an untrusted certificate, incorrect credentials, and a denied topic. 10: explain which boundary rejected each attempt. | Verified connection succeeds and unauthorized attempts fail for understood reasons. |

Do not demonstrate disabling certificate checks as the solution to a failed secure
connection. Timing-dependent QoS effects use prepared traces or controlled faults;
do not assume a duplicate occurs spontaneously during the class.

<a id="sto-session-05"></a>

## Session 5 - Radio, LoRaWAN, and application integration

Tue, 26 Jan 2027, 09:40–12:05.
Planning deadline: Tue, 2 Feb 2027, 23:59 (Europe/Vienna).

Purpose: distinguish radio communication from a network service and trace remote
telemetry through a LoRaWAN application path, then expose the same application measurements to an AI host.
Materials: suitable LoRa nodes, operational gateway and TTN application, credentials,
payload decoder, MQTT client, labelled captures and an independent MCP server/host fixture.

| Unit | Minutes | Experiment | Explanation and practical work | Exit evidence |
| --- | --- | --- | --- | --- |
| 5.1 | 45 | E14 | 10: LoRa radio, compact payloads, airtime and energy/range tradeoffs. 25: exchange small messages and compare permitted settings. 10: explain observed radio information and limitations. | A radio exchange plus a justified transmission choice. |
| 5.2 | 45 | E15 + E16 | 8: trace a pre-provisioned Class A node and its gateway. 15: send one changed payload and decode the live uplink. 14: queue a bounded setting and trigger the next permitted uplink. 8: annotate receive windows and any missing delivery. | One uplink, decoded units and a downlink timeline with live or captured evidence identified. |
| 5.3 | 45 | E20 | 6: distinguish host, client, server, backend and device. 17: complete the measurement and history handlers/schemas in the supplied SNode.C MCP starter. 12: change the ESP32 report interval and call both tools from the prepared AI host. 10: compare the answer to the returned timestamps and units. | Two tool calls with arguments, results and a comparison supported by two identified observations. |

Use the configured regional parameters and current network policy. The instructor
prechecks gateway coverage and credentials. Captures preserve the analysis activity
if the external service is unavailable, but do not count as a successful live join.

<a id="sto-session-06"></a>

## Session 6 - Actuation, energy, and design choices

Tue, 2 Feb 2027, to be announced.
Planning deadline: Tue, 9 Feb 2027, 23:59 (Europe/Vienna).

Purpose: connect physical action and power demand to technology selection, and
trace a bounded AI request to an independently observed device outcome.
Materials: suitable low-voltage load/driver, power measurement, prepared sleep
firmware, an independent command/MCP starter and candidate PCO requirement cards.

| Unit | Minutes | Experiment | Explanation and practical work | Exit evidence |
| --- | --- | --- | --- | --- |
| 6.1 | 45 | E17 | 10: load power, MOSFET/transistor switching, inductive protection, PWM, hysteresis. 25: drive a prepared load and apply a local rule; remove networking. 10: explain physical response and local limits. | Observed load behaviour and defined operation without the network. |
| 6.2 | 45 | E18 | 10: power, energy, duty cycle, sleep, and storage/charging roles. 25: measure operating modes and compare reporting intervals. 10: calculate an energy estimate and its limitations. | Measured comparison including the development board and attached peripherals. |
| 6.3 | 45 | E21 | 6: trace a bounded LED pulse request. 12: complete the command handler and validation. 12: run normal, invalid, unavailable and stale cases with the prepared fixture. 5: change the firmware pulse cap and compare the observed outcome. 10: transfer one design decision to PCO. | Correlated request, delivery and observation, plus a stakeholder requirement, chosen interface and remaining uncertainty. |

The final design exercise is a transfer task, not a full-system implementation.
Carry its uncertainties into PCO session 1. Students retain their independent
examples and notebooks as next semester's reference material.

## Where the time comes from

E10 uses a prepared service, seeded history and browser page. Students inspect and change their behaviour within 3.3. In 5.2, E15 and E16 share one configured node, decoder and capture. Gateway provisioning, broker setup and repeated join attempts belong to instructor preparation. Session 5.3 uses the released unit for E20. BLE (E19) becomes an optional independent card with zero scheduled minutes. E21 absorbs the existing design-transfer discussion within 6.3. No extra contact or compulsory homework time is assumed.

## Completion check

Review outcomes using [assessment evidence](assessment.md). A successful flash or
plausible display is insufficient: students should explain what was measured, what
the result means, and what happened under the deliberate fault or variation.
