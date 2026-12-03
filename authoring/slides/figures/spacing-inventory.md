# Circuit spacing inventory and review

Historical baseline: the 35-page theory reference, 92-page workshop deck, and its companion.
The initial review below covered six theory circuits in seven placements. PDF page
numbers include the title page. The LED circuit is intentionally reused.
Spacing definitions are authoritative in [AGENTS.md](../../../AGENTS.md), under
"Circuit spacing and review". This inventory identifies the pairs and records
the review; it does not maintain a second set of spacing constants.

## Session 1 v2 placements

[Slide-to-figure assignment](../../../planning/session-format-v2.md). The worked LED circuit retains the 2 cm series pitch, 0.8 scale and separate pin labels. The breadboard review covers board-name and pin-label separation, the GPIO leads and the capacitor labels at the row-15 and row-20 leads.

- **[divider-adc-model](divider-adc-model.tex)** — R1/R2 spacing, tap and paired ADC/GND terminals.
- **[pullup-model](pullup-model.tex)** — Pull-up, switch, source and GPIO return.
- **[e01-gpio-timing](e01-gpio-timing.tex)** — Aligned ideal GPIO2 levels and intervals.
- **[contact-bounce](contact-bounce.tex)** — Illustrative S1 contact on a millisecond axis.
- **[acceptance-timing](acceptance-timing.tex)** — Raw candidate and accepted levels on a shared clock.
- **[debounce-signals](debounce-signals.tex)** — Contact, capacitor and GPIO33, with illustrative thresholds.
- **[breadboard-strips](breadboard-strips.tex)** — Continuity within two five-hole strips.
- **[block-map](block-map.tex)** — Four independent blocks and GPIO names.
- **[build-flow](build-flow.tex)** — USB upload and serial return path.
- **[led-iu-sketch](led-iu-sketch.tex)** — Illustrative LED voltage/current working point.
- **[rc-sampling](rc-sampling.tex)** — Calculated capacitor samples and ADC limits.
- **[rc-tau-compare](rc-tau-compare.tex)** — Calculated crossings of the 63% level.
- **[led-voltage-example](led-voltage-example.tex)** — Worked 330 Ω LED loop with the output-model enclosure and shared voltage symbols.
- **[rc-threshold-crossing](rc-threshold-crossing.tex)** — Calculated fall toward a final level, with the threshold and crossing time marked.
- **[rc-crossing-example](rc-crossing-example.tex)** — Charge samples and an interpolated crossing from the shipped example CSV.
- **[session-01-breadboards](session-01-breadboards.tex)** — Bench and exercise views with row, rail, pin and polarity labels.

## Historical circuit reviews

## GPIO output-model enclosure: pair inventory before revision

The previous LED loop put an unenclosed source across an additional GPIO/GND
interface, allowing a reader to infer an external battery. The accepted preview
encloses the source inside the simplified ESP32 HIGH-state model.

| Pair or relationship | Required review |
| --- | --- |
| Model enclosure–source, voltage arrow and labels | All internal symbols and labels fit with visible clearance; enclosure is visually distinct from conductors. |
| Model enclosure–GPIO/GND terminal | Two labelled open terminals on the boundary; no extra supply or ground branch. |
| Terminal–external resistor/LED branch | Direct leads with no unnecessary bends or junction dots; expanded horizontal space accommodates model and loop annotation. |
| Resistor–LED | Retain standard 2 cm spans, common symbol size and drawing scale. |
| Voltage references–source/load nodes | Retain positive-to-negative references for UGPIO, UR and ULED and matching equation signs. |
| Loop arrow–LED label and enclosure | Dashed clockwise traversal remains separate from symbols; its label sits below the external loop. |
| Complete figure–slide prose | Widen the figure column instead of shrinking symbols; check both lecture placements, shared workshop slide and companion. |

### Completed review

The accepted source model is now the shared figure for lecture pages 13–14,
workshop page 27 and its actual import on companion page 31. Visually checked all
four placements: internal source/enclosure clearance, GPIO/GND labels, voltage
arrows and polarity, resistor/LED spacing, loop-arrow separation, equation and
surrounding prose. Component paths remain 2 cm and the common drawing scale 0.8;
expanded model/lead spacing is the documented allowance for the enclosure and
labels. Figure columns are wider; no component symbols were shrunk. All source
and load voltage references point downward; clockwise traversal goes up through
the source and down through the loads. There are no extra branch dots or ground
connections. No overfull/underfull boxes remain.

## Inventory made before figure changes

Both the rendered deck at a common magnification and the LaTeX geometry were
inspected. The user's debounce example exposes the most obvious problem: RP and
RS nearly pinch the signal junction, while C sits much farther below the signal
line. Its branch components have no consistent row alignment.

| Circuit | PDF pages | Pairs and relationships requiring review | Initial evidence |
| --- | --- | --- | --- |
| LED voltage loop | 10, 11 | R-LED, body-bend, source-load columns, arrow-body, arrow-label, loop-symbol, figure-prose | Two equal 1.8 cm component spans, with 0.8 drawing scale; labels/arrows need a consistent clearance baseline |
| Unloaded divider | 12 | R-R, R-junction, junction-output, body-bend, source-branch, body-label, ground-return | 1.7 cm component spans and 0.85 scale make bodies and lead lengths differ from other figures |
| Loaded divider/current law | 13 | R-R, R-junction, junction-bend, parallel R-R, source-branch, current-arrow-junction, junction-label, ground-return | 2 cm component spans at 0.8 scale; branch separation differs from the unloaded divider; ground branches need consistent presentation |
| Switched RC circuit | 18 | Switch-contact-wire, switch-R, R-junction, junction-C, junction-output, body-bend, source-branch, label-wire | Fixed switch anchors feed a variable-length resistor path; 0.75 scale differs from the resistor/current-law diagrams |
| Pull-up button | 26 | R-switch, R-junction, junction-output, source-branch, body-label, ground-return | Resistor and switch spans differ; signal clearance must match the divider examples |
| RC/Schmitt button | 29 | RP-RS, RP-junction, RS-junction, RS-switch, junction-C, parallel branch alignment, junction-buffer, buffer-output, labels, ground-return | Spans of 1.7, 1.3, and 1.4 cm at 0.75 scale crowd the junction; C is centered low in a long branch |

Source spans describe layout, not measured physical circuit dimensions. A component
body is smaller than its complete `to[...]` path; checking path length alone is
insufficient. The rendered body edges, leads, dots, text, and arrowheads matter.

## Pair classes

Workshop inventory before construction: board rectangle-pin label; open signal
terminal-upward board lead; ground lead-board return; supply pin-return rail;
GPIO18 lead-R-UC junction-C; divider tap-GPIO34 branch; meter body-probe wires and
voltage arrows; pull-up-sense-junction-switch; Schmitt A/Y pins-body, VCC/GND leads,
bypass capacitor-supply/return, fixture output-GPIO33. All use the existing common
scale and component pitch. Full-width slides reserve space for the complete board
symbol; no symbol is reduced to fit a narrow column. Circuit pin locations are
schematic positions rather than a physical header map.

| ID | Pair or alignment | Instances |
| --- | --- | --- |
| P01 | Resistor-resistor in series | Both dividers; RP-RS in debounce |
| P02 | Resistor-LED in series | LED loop |
| P03 | Resistor-switch in series | Pull-up button; RS-button |
| P04 | Resistor-junction | Divider tap; loaded-divider split; RC output; debounce signal node |
| P05 | Capacitor-junction | RC output; debounce signal node |
| P06 | Component body-wire bend | Components adjoining supply and return rails |
| P07 | Junction-wire bend | Loaded branch; switch routing; return branches |
| P08 | Junction-open terminal | ADC, input, and output connectors |
| P09 | Junction-buffer body | Debounce RC node to Schmitt input |
| P10 | Buffer body-output terminal | Schmitt output to GPIO |
| P11 | Source-adjacent branch | Battery versus load/sensor column in every circuit |
| P12 | Parallel branch-parallel branch | Loaded divider; RS/C branches; source/load columns |
| P13 | Component-ground or return rail | R2, LED, capacitor, button, and battery returns |
| P14 | Component body-component label | R, C, LED, button, battery, and Schmitt labels |
| P15 | Label-label or label-unrelated wire | Supply versus RS label; junction versus current labels |
| P16 | Current arrow-component body/junction/bend | R and switch/R paths; current-law branches |
| P17 | Voltage arrow-component branch | Source, R, and LED voltage references |
| P18 | Voltage arrow-label/polarity marker | UGPIO, UR, ULED and their signs |
| P19 | Loop traversal arrow-symbol/wire/text | LED voltage loop |
| P20 | Switch contact-external lead/bend | RC changeover switch; button switch |
| P21 | Ground-ground/return alignment | Common return rails and ground stubs |
| P22 | Figure boundary-slide text/header/footer | All seven placements at their actual presentation size |
| P23 | ESP32 signal terminal-GND terminal/ground symbol | Every drawing that shows an external ADC, GPIO, or output connection |
| P24 | Voltage arrow-its two reference nodes | Uin/Uout in the divider, US/UC in RC and debounce, GPIO/input voltage references |
| P25 | Signal junction-upward lead-open terminal; terminal-pin label-MCU caption | LED (pages 10/11), divider (12), RC (18), pull-up (26), and Schmitt output (29). Before this correction, signal circles sat directly on the horizontal wire; no distinct upward pin lead was drawn. |
| P26 | Filled dot-actual conductor degree | Workshop GPIO elbows and ordinary series joins had unjustified dots; retain only real branching nodes. This supersedes the earlier blanket dot-at-pin-lead convention. |
| P27 | Pin alignment-component alignment-route bends | Workshop output/supply pins were offset from their component columns; align them to remove avoidable short doglegs. Keep only topology/clearance-driven bends. |
| P28 | Meter terminal-probe lead | Use the actual CircuitikZ voltmeter anchors rather than a separately drawn circle with approximate lead endpoints. |
| P29 | Ground stem-return wire-branch T-junction | The ground stem is a third conductor: workshop board-return tees and the lecture LED return tee require filled dots. Ground-symbol endpoints with only two conductors do not. |
| P30 | Instrument marking-page orientation; instrument terminal-lead | The old vertical voltmeter rotated its V. Use an upright native round meter with correct terminal anchors, and visually check V/probe polarity in slide and reader. |
| P31 | Physical MCU GND return-redundant reference symbol | Follow-up requested after the voltage/junction/routing/instrument audit: remove extra reference-ground symbols from student wiring diagrams whose return already reaches MCU GND; then re-count dots and inspect every affected figure visually. Conceptual lecture reference grounds remain distinct. |
| P32 | GPIO/supply voltage reference-actual positive and return pins | A source-voltage arrow beside only the GND wire was misleading. Use the actual GPIO/3V3-to-GND node pair; in the full wiring figures these source connections share a row, so their reference is horizontal. |

Internal plate separation, switch-contact separation, arrowhead shape, and resistor
body proportions belong to CircuitikZ. Do not redraw those internals to force a
layout grid. Extend external wires and use actual component anchors instead.

## Review method

1. Establish the spacing definitions in AGENTS.md before adjusting circuit figures.
2. Apply the same geometry and label baseline to all six circuits.
3. Check the LaTeX against the pair inventory and electrical connectivity.
4. Render all seven circuit placements at one common magnification.
5. Inspect body-to-dot clearance, alignment, labels, arrows, and slide boundaries
   visually. Correct the figure source and repeat only the affected render checks.

## Result

Applied the definitions and inspected every occurrence in the rebuilt PDF at the
same 1400-pixel page width. Source geometry was reviewed as well. The final build
has no overfull boxes; the initial RC and debounce column overflows were corrected
by giving those figures adequate column space rather than reducing symbol scale.

| Circuit | Source check | Final visual check |
| --- | --- | --- |
| LED loop, both occurrences | Standard R/LED spans and branch pitch; common scale; equal arrow offsets/insets; single ground reference | Leads and voltage references are balanced. The smaller, unlabelled loop arrow stays clear of the source, component labels, and wires. |
| Unloaded divider | Standard resistor spans, source column, signal branch, and ground level | Equal lead gaps around the tap; labels and ADC terminal are clear. |
| Loaded divider | Standard R1/R2/RL spans and branch pitch; aligned lower resistor centres and common return | Split junction, current arrows, branch labels, and ground presentation are separated clearly. |
| Switched RC | Standard resistor/capacitor spans, explicit fixed switch anchors, gridded external routing, common scale | Switch leads turn after adequate straight wire. Resistor, output junction, capacitor, ADC label, and supply label are clear. |
| Pull-up button | Standard resistor/switch spans, source column, signal branch, and common scale | Input junction has a clear lead above and below; button/value labels and terminal remain distinct. |
| RC/Schmitt button | Standard RP/RS/button spans; shared signal row; RS/C centre alignment; common return; buffer/output spacing | The user's crowded-junction example is corrected: equal resistor lead gaps, aligned capacitor, clear buffer wiring, external supply label, and one readable ground reference. |

Automated checks confirmed six circuit environments with the common scale, one
symbol/label configuration, and a successful final build without overfull boxes.
The body/label/arrow and page-boundary review was visual; it was not inferred from
those automated checks. Electrical behaviour and hardware validation were outside
this spacing review.

## Whole-deck schematic and equation agreement audit

Scope: all 35 PDF pages, reviewed visually at the same magnification and against
the authoritative TeX. The base rule is in AGENTS.md under "Schematic, equation,
and MCU-interface agreement". The following checks extend the earlier spacing
review; they do not claim hardware validation.

| PDF pages | Content | Agreement check and correction |
| --- | --- | --- |
| 1-8 | Course context, ESP32 workflow, first experiment, LED motivation | No unreferenced electrical equations or implied external pin wiring; ESP32 context remains explicit. |
| 9-11 | Ohm's law, LED calculation, voltage law | UR replaces the remaining generic U in the resistor explanation. R, I, UGPIO, UR, and ULED match the shared figure. GPIO/GND terminals and the ground symbol identify the ESP32 side. The output model and loop signs remain explicit. |
| 12 | Divider and ADC | Added directed Uin and Uout references; Uout runs from the divider output to its common return. Paired ADC/GND terminals and MCU-side ground are shown. R1/R2 match the divider equation and numeric assumptions. |
| 13 | Current law and loaded-divider model | R1/R2/RL and I1/I2/IL agree with the junction equation; US names the source reference. The text identifies the generic model rather than implying a missing ESP32 connection. |
| 14-16 | Experiment and interpretation context | Measurement and acquisition descriptions remain consistent with the corrected LED/divider examples. |
| 17 | Capacitor charge | QC = C*UC identifies the same capacitor and voltage used in the following schematic. |
| 18-19 | Switched RC circuit and response | Added US/UC arrows and ADC/GND ports with MCU-side ground. R, C, and S1 match the prose. Defined U0 = UC(0), the switching-time origin, and the charging/discharging initial conditions. |
| 20-21 | RC curves and numeric example | Normalized UC/US axis and the stated discharge initial condition agree; the supply assumption is named US. Values remain consistent with R, C, and tau. |
| 22-25 | Acquisition, filtering, button motivation | Statements about observation and input levels preserve the signal/reference distinction and the MCU task. |
| 26-27 | Pull-up circuit and pressed current | Named RP/S1 and directed US/Uin references. Added GPIO/GND terminals with ground on the ESP32 side. The current equation now uses US/RP, matching the named schematic elements and assumptions. |
| 28 | Contact bounce | The trace identifies contact S1; open/closed meaning remains explicit and illustrative. |
| 29-31 | RC/Schmitt circuit, calculation, signals | Added US/UC references and GPIO/GND ports with MCU-side ground. S1 matches the button description. UC,closed is the held-button value of UC; the parallel-resistance operator is defined. Signal labels identify S1, UC, and GPIO. Model thresholds remain labelled as illustrative. |
| 32-35 | Software acceptance, responsiveness, final experiment, review | No competing voltage names or missing circuit equations; GPIO events remain distinct from raw contact transitions and physical voltage. |

Five distinct MCU-facing circuits, shown in six places, have paired signal/return
connections. The sixth circuit is the explicitly scoped generic current-law model.
All seven circuit placements retain the common scale and spacing baseline; the
extra arrows and ground connections are included in their layout review.

## MCU pin-lead correction

P25 was inventoried before this change. All five MCU-facing circuit designs now
have the upward signal lead and open-circle endpoint specified in AGENTS.md,
with a filled dot only where the lead creates a true branch (P26 supersedes
the earlier unconditional dot convention). The shared LED figure
updates both of its slide occurrences. Pin labels and ESP32 captions were moved
where needed; signal/ground alignment, circuit scale, and voltage arrows remain
consistent.

Rebuilt the deck and visually inspected PDF pages 10, 11, 12, 18, 26, and 29 at
1400-pixel page width. All six placements have clear leads, terminals, labels,
and slide boundaries. Source checks confirm the common pin-lead geometry in the
three shared MCU figures and both inline figures. The build has no overfull or
underfull box warnings. No hardware behaviour changed or was tested.

## Workshop completion and follow-up audit — 29 November 2026

The voltage/junction/routing/instrument pass was completed before the separate
physical-return follow-up. All seven theory placements (10, 11, 12, 13, 18, 26,
29) were inspected visually and in source. False dots at signal elbows were
removed; the LED's ground-stem T-junction has its required filled dot. These are
conceptual models, so their reference-ground symbols remain appropriate.

The following workshop placements and their embedded companion versions were
reviewed visually. All 92 workshop and 97 companion pages were rendered and
reviewed for layout; circuit details were checked at larger magnification too.
The companion embeds the actual workshop pages rather than redrawing them.

| Workshop pages | Family | Source and visual result |
| --- | --- | --- |
| 8, 18 | LED and voltage measurement | GPIO23 and GND aligned with branches; horizontal UGPIO references those actual nodes. Upright native V meter and upper red/lower black connections; two true measurement tees retain dots. No ground glyph/dot at the ordinary return bend. |
| 19 | Divider | 3V3/GND source reference and output-to-return arrow; only the midpoint ADC tap needs a dot. Full GPIO34 and GND wires; no redundant ground glyph. |
| 22 | Generic Kirchhoff current model | Labelled conceptual model shared with theory reference; branches, current arrows, reference source/ground and equation agree. No omitted board wiring is implied. |
| 35 | RC acquisition | GPIO18 excitation, GPIO34 tap and physical GND return; source/UC arrows, polarity, R/C labels and firmware match. Dot only at the ADC tap. |
| 52, 53, 54 | Floating/external/internal pull-up | Series continuation and return bends have no dots. External-pull-up sense tee retains its dot. Straight input route for floating/internal cases; horizontal supply reference in the external case. |
| 57 | RC/Schmitt fixture | Every U1 power/return and bypass wire has a physical destination. Cdec/RP centres align; sense/cap and actual supply/return tees have dots. No dots at rail-end elbows, no net/ground glyphs. Moving Cdec's label left cleared its earlier collision with RP. |
| 60 | Raw button plus LED | Physical common return; required three-way dot at the button/LED return remains. No extra glyph or dot at the board-return bend. |

P31 is completed: all complete practical circuits in workshop-circuits.tex use
explicit MCU returns without ground/net glyphs. The wiring and conceptual-model
rules are distinguished in AGENTS.md. Reader-only breadboard/button contact
figures were also inspected: hole/pin circles are terminals, while the two actual
button contact tees have dots. Voltage arrows are explained as annotations, not
additional wires. The final PDF logs have no overfull/underfull box warnings.
This is document/source verification, not a physical measurement or hardware test.

### GitHub prose follow-up

The later GitHub download/navigation edits rebuilt both decks and the companion
(92/35/98 pages respectively). Circuit sources and firmware bytes did not change.
The prior 97-page companion figure audit still applies to those embedded diagrams;
changed prose and setup pagination were checked separately. Student resource
links now lead from the session README to the same reviewed board/circuit assets.

## Session 2 profile circuits

| Drawing | Geometry and connections to review |
| --- | --- |
| ADCSamples | Common 0.8 scale. Two open signal terminals with the voltage arrow directed from input toward return. Plot dots lie on the illustrative curve. |
| DACStaircase | Common 0.8 scale. The illustrative trace holds at each update. Time and code use separate aligned rows below the voltage trace. |
| DACLoadCircuit | European controlled voltage source and components on 2 cm spans. The source voltage depends on code D. Dots mark the output measurement and ground branch. The return and DAC output voltage arrows are separate from conductors. |
| IICProfileBus | European resistors on 2 cm spans, spaced 2 cm apart and aligned above the SDA and SCL buses. Black dots mark the two pull-up branches and the four intermediate device taps. The final target connections are two-way bends, and unconnected crossings have no dot. Addresses and select states stay inside the device boxes with margins. The heavier 0x23 outline and SCL tap mark the addressed target. All blue SDA segments use the original line weight. |
| IICEquivalent | Common 0.8 scale and 2 cm component spans. Four black junction dots on SDA and three on the return in each panel. The right-hand return dot includes the ground-symbol stem. Switch contact circles stay open and separate from junction dots. |
| IICTransaction | The address and R/W bit have separate labels under the 27-clock trace. The brace spans the seven address bits in the decoded row. Twenty-seven dashed guides connect each SCL HIGH centre to SDA. ACK/NACK labels sit on the same x coordinates above SCL. Dotted lines mark START, STOP and the three byte ends after the ninth clocks. |
| SPITiming | Eight rising edges each have aligned dashed segments through MOSI and MISO. The gap leaves the decoded values clear. Dotted guides mark CS transitions. |
| ADCToDACChain | Signal flow runs from the LDR divider through ADC, software and DAC to the LED load. The arrows label analogue voltage and digital numbers. |
| Duplex overview | Three directional diagrams contrast one-way UART, alternating SDA ownership in two snapshots and simultaneous SPI or UART data lines. The three panels align endpoint labels and use the same arrow styles. No timing guides apply to the direction arrows. |
| UARTTiming | Ten dashed guides per lane cross RX and TX at their nominal bit centres. The TX start is offset by 1.5 bit periods. Dotted guides mark each lane’s start and character end. |
| IICRecapTiming, SPIRecapTiming and UARTRecapTiming | Three illustrative strips show 0x52 from the other device. SPI and UART also show 0x41 from the ESP32. Each shares the sampling and boundary styles of its full diagram. The I2C strip marks the omitted address and ACK with a break between START and the data phase. |
| SPIProfileBus | Common 0.8 scale. Three shared signal lanes and three independent select routes. Six black dots mark the intermediate device taps. The shared lanes end at two-way bends into the final target, and unrelated crossings have no dot. Selection states sit inside each device box. The heavier RC522 border and CS A route mark the selected target. |
| UARTDuplexLink and UARTSenderLink | Common 0.8 scale. The full-duplex panel crosses two directed TX-to-RX wires without a junction. The send-only panel connects RX and leaves TX open. The full-duplex example shows both signals on the same UART. Both panels show a separate common ground path. |

### Session 2 junction-dot audit

| Slide | Schematic | Intended black junction dots |
| --- | --- | ---: |
| 10 | ADC input model | 0. Input and return are separate terminal-to-device paths. |
| 11 | DAC staircase | 0. Plot guides show updates; the trace is not a circuit. |
| 12 | LDR divider model | 2. Tap and reference-ground junction. |
| 14 | Loaded DAC output model | 2. Output measurement node and conceptual ground junction. |
| 18 | I2C multi-device profile | 6. Intermediate device taps and the two pull-up branches. |
| 19 | Open-drain SDA circuit, two states | 7 per panel. Four SDA branches and three ground branches. |
| 25 | SPI multi-device profile | 6. Intermediate taps on the three shared signals. |
| 30 | Full-duplex UART and send-only GPS | 0. The full-duplex signal crossing is unconnected. Both grounds are terminal-to-terminal paths. |
| 38 | LDR and capacitor bench schematic | 2. ADC tap and capacitor return. |
| 42 | Trimmer with voltmeter | 2. Wiper and meter return. |
| 46 | DAC output to a red LED and fixed series resistor | 0. The LED, resistor and removable return jumper form one series path. The breadboard uses separate A–E row 25, A–E row 20 and F–J row 25 strips. |
| 48 | DAC to ADC bridge | 0. A single F–F signal lead joins two named ESP32 terminals. The optional meter uses a breadboard strip with holes at A25, B25 and C25. |
| 53, 64, 70 | GY-302, RC522 and GT-U7 header schematics | 0 per drawing. The leads go directly between distinct pin terminals. |
| 70 | UART loopback schematic | 0. One signal line between two terminals. |

Board layout drawings use breadboard holes and strip marks. They remain distinct
from schematic junction dots.
