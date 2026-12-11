# Session deck format v2

The published Session 1 at 8876e6b, tagged locally as sto-s01-v2-reference,
is the reference for Sessions 2–6. This specification is binding. Apply
[the Definition of Done](session-dod.md) before publishing.

## Publication and source layout

Publish one 16:9 PDF and one README entry in STO/sessions/session-NN/. Keep
that README URL stable for Moodle. Link the deck, setup, local notebook
template, starters, assignment guide, pinout and ZIP from that entry.
Put setup.md, notebook-template.md,
exercises/, assignments/ and resources/ beside it. Keep slides, canonical
firmware, packaging, tests, session metadata and instructor material under
authoring/session-NN/. Keep shared TeX, figures, style and assets under
authoring/slides/. Session metadata gives the page budget and toolchain used by
the checks. The instructor guide carries timing, kit returns and rehearsal
findings. Address students directly in full sentences, define terms on first
use. Use clock ranges for the student timetable and keep per-task timing
estimates, internal status and authoring notes in instructor material.
Examples: [student entry](../STO/sessions/session-01/README.md),
[instructor guide](../authoring/session-01/instructor-guide.md).

## Opening and navigation

Start with the native master title and native Session page. Session 1 places
the course introduction between those two pages. Follow with Today & how we work, Parts per pair, Before
Session N – do this at home, Topics in Theory, Exercises, Assignments,
Wrap-up and Appendix, in that order. Today and Parts are single slides.
Use native part pages for home preparation, theory, exercises and assignments.
Use native section pages for each theory topic, Before you start, and each
exercise. Assignment and appendix sections use the ordinary frame layout.
Use the theme without runtime patches. Structure pages show their children and
display each number once. Native section pages show the part title, short
section subtitle, shaded peers and the current section's subsections.

Generate Topic, Exercise and Assignment N.y via the shared \topic, \exercise
and \assignment macros. Use a stable topic key; the exercise and assignment
reuse its number even when reordered. Use descriptive short and long headings.
Generate displayed cross-references with \ref, \pageref or \CoursePage. File
paths, example filenames and student Markdown use the numbers students see.
Examples: [deck order](../authoring/session-01/slides/session-01.tex),
[shared layout](../authoring/slides/session-layout.tex),
[theory headings](../authoring/session-01/slides/theory.tex).

## Successive decks

Session 1 owns the course introduction, general tool and Git setup, IDE and
terminal workflows, bench preparation, serial capture, submission and general
troubleshooting. From Session 2 onward, use the title and native session
opening followed by new session material. Refer students to the Session 1
working rules in Today, and list the reused kit on one line with only the
additions itemised. Keep any necessary conceptual recap brief and linked.

Keep subsequent home preparation to Sync fork and pull, any new dependency
and the first new build. Before you start shows the session's pins, layout and
links to the shared workflows. The submission slide and guide give the current
deadline, folder paths, evidence filenames and a reference to the shared
procedure. The appendix covers faults introduced in that session and points to
the Session 1 recovery route for general issues.

Cross-deck PDF links use stable named destinations generated from frame or
section labels, via \SessionOnePage and the shared action macros for build,
upload, monitor and capture. Check links against the published Session 1 PDF.
Do not use typed page numbers or generated numeric destination names for
cross-deck links. If a necessary label is missing, verify that adding it leaves
Session 1 text and rendering unchanged. Publish the destination with the next
authorised Session 1 release before relying on it in student material. Later
student Markdown links to the relevant headings in the Session 1 setup and
submission guides and keeps only new session instructions.

## Readiness and kit

In Session 1, use Today to explain theory, the break, pair work, at-home
assignments, roles, live checks, local notes and graded evidence. In successive
decks, show the topics, timetable, kit handoff and deadline, and link the
Session 1 working rules. Each partner shows the board
and port, uploads and demonstrates a predicted change. List one part per row with its
quantity immediately after the session introduction in Session 1. Its home
checklist includes installation, Python when used, Git, fork and clone, verification of
origin, a first successful build and what to bring. Give PlatformIO in VS Code
as the main path, Arduino IDE as the supported alternative and PlatformIO CLI
as optional. Put installation before opening the starter. Building needs no
connected board. Examples: [parts](../authoring/session-01/slides/parts.tex),
[home setup](../authoring/session-01/slides/tool-setup.tex),
[student setup](../STO/sessions/session-01/setup.md).

## Topics in Theory

Open with a continuing real project story, the symptom in a native Problem
alert block beside a visual, and the consequence under In your project.
Use three or four story sentences. When a topic introduces interfaces, put
their profiles first among its theory slides. Follow with one or two slides
for laws or protocol details. Each named law
block gives the formula, a symbols and units line, and one sentence
interpreting the relationship. Centre the formula in the native block one
size above the body text. Limit derivations to three lines. Follow with
an Exemplary problem, a concrete worked application that uses the laws,
gives hardware and software ideas, and closes with a Next topic handover.
The final topic hands over to the theory summary when present, or to the exercises after the break.

Keep theory conceptual. Use abstract circuit nodes and labelled calculated
or illustrative data. Label the signals in theory figures and comparisons.
Put GPIO mappings and numbered controller labels in the practical parts.
Keep breadboard views, rows, columns, rails, jumpers, probes, starter names,
code excerpts, edits,
run steps, serial examples, exercise footers and in-class/optional logistics
in the practical parts. Recalculate values, units and thresholds. Distinguish
the sampling rate needed to avoid aliasing from the sample spacing needed to
record a curve's shape. Explain when an analogue filter is necessary.
Examples: [stories and theory](../authoring/session-01/slides/theory.tex),
[law blocks](../authoring/session-01/slides/laws.tex).

### Interface profiles and comparison

Give every newly introduced interface or protocol a theory profile. Declare its
name in the session metadata's interfaces list. Use a slide and bookmark titled
“Meet [interface] – [descriptive subtitle]”. Place all profiles for a topic
before its detailed theory. Treat paired interfaces such as ADC and DAC at
comparable depth, with a profile and worked relation for each. Use two or
three sentences and a compact signal
and frame, transaction or sample sketch in the left column. For a bus, include
a multi-device figure that explains what is shared and how a device is selected.
Interface theory and profiles teach what the interface defines. Put
device-specific command and register formats in the instructor guide or in an
exercise that clearly labels the device detail. Use theory-level signal names
and distinguish specified limits from typical values. In profiles and comparisons, capability rows state the capability
first. The lab value follows as “here: …”.

Use these capability rows in order in the right column:

1. Purpose
2. Lines
3. Clock
4. Topology / selection
5. Direction
6. Electrical
7. Typical speed
8. Distance
9. Error detection
10. Typical devices
11. On the ESP32
12. Strengths / limits

A network or radio session may adapt the labels for its layer and board. Use
one fixed row set throughout that session. Put teaching summaries across interfaces
in an unnumbered Summary section at the end of Topics in Theory. Use a compact
comparison table with the same rows and link its headings to the profiles. Link
the summary from the final exemplary problem and the comparison from the exercise
conclusion. Close the summary with the handover to the break and exercises.
Put pure lookup summaries in Wrap-up. Cite primary sources for specifications
and examples in the instructor guide and course references. Keep profile and
comparison text at least as large as the deck's footnote size.

### Bit-level timing diagrams

Use mid-grey dashed guides where the receiver samples and lighter dotted lines
at frame or byte boundaries. Draw guides behind the waveforms, thinner than
the traces, with clear space around bit values and labels. Draw dotted lines
only at protocol boundaries, such as START, STOP and the end of each ninth
clock for I2C, CS edges for SPI, and the start edge and character end for UART.
Keep the two guide styles distinguishable in greyscale at projection size.
Label illustrative choices of sample time, such as the middle of the SCL HIGH
interval on an I2C diagram. Use the legend “Dashed = receiver samples ·
dotted = frame/byte boundary”.

Colour data traces and their bit digits blue when the ESP32 drives
and red when the other device drives. Change colour at the bit boundary on a shared
line. Attribute I2C ACK/NACK slots to the receiver, including a released NACK.
Keep clocks and selects black. Use distinct lightness for greyscale and keep
text labels that identify each driver. Use the legend “Blue = the ESP32 drives ·
red = the other device drives”.

## Exercises

Session 1 teaches the common work in Before you start: open, build, select the
port, upload, monitor, set up the bench and save raw serial output in both
supported IDEs. Later sessions link to those pages.
Place the ESP32 beside the breadboard on a non-conductive surface when using
male-to-female leads. Show the pin map, both ends of each lead, component
orientation and both meter probes. Each exercise starts independently from its
own supplied project. Prefer one ESP32-centred project per exercise with a
purposeful code change. Link it at first use. Its first slide links to the
Exemplary problem by page,
states what students will do, and gives In class, Projects and the optional path.

Follow with Electronics, Code, optional ☀ exploration or demo, and Learned.
On Code slides ask for a prediction and show the expected observation. Use at
most 12 verbatim code lines per excerpt and put explanatory comments outside
it. Learned closes with three or four outcomes, In PCO and Next. Keep
Checkpoint and Notebook footers on one line.
Examples: [common workflow](../authoring/session-01/slides/before-exercises.tex),
[LED and divider](../authoring/session-01/slides/exercise-2.tex),
[button and demo](../authoring/session-01/slides/exercise-4.tex).

## Student action format

Use one task title, one Goal sentence and one flat numbered list wherever
students act, on slides and in Markdown. Start each step with an imperative
verb and give it one action. Limit it to two slide lines or one Markdown
sentence. Resume the number series across task slides using the shared steps
environment. Number each USB state change, edit and save separately. Use one
level of lettered substeps for wiring, probes, menus or OS variants. Name the
exact menu, pin, row, file or control. Spell out upload and monitor actions
and link to their workflows by page within a deck or by named destination across decks. Put one command per step in code
formatting with an attached “→ Expect”. Attach each “✗ If not” recovery to
the step it repairs. Keep instructional prose inside Goal, steps, their Expect
or If not lines, and the specified exercise leads and footers. Reference
tables, figure captions and checklists retain their own formats. Label
figures and code by generated step number or range, whichever column they
occupy.

Use one continuous sequence in every exercise. Give core actions numbers
1 through N in page order. Put all ☀ actions after the core and continue
with N+1. Use the exercise key for every step list, including lists split
across columns or slides. Put an alternate fixture under its core wiring
step as a lettered recovery, sharing the top-level numbers with the usual
route. Use generated step references throughout.

Finish each core starter with a visible working observation. Restore shipped
operating constants after any fault trial, save and deploy the restored source
and confirm recovery. A measured calibration may stay in place. A fallback
fixture keeps the setting required for that route. Declare an alternate
starter configuration under `core_fallback_defaults` in the session metadata.
Introduce its lettered actions with `\corefallback{project}{message}`.
Author literal changes as
`Set NAME = value` or `Restore NAME = value` using the inline code macro. Mark
the final working observation for each starter with `\coreend{project}{observation}`
so the checker can compare final literal values with the starter.
Examples: [shared step macros](../authoring/slides/session-layout.tex),
[OS choices](../authoring/session-01/slides/tool-setup.tex),
[student setup](../STO/sessions/session-01/setup.md).

## Assignments and local records

Match the topic number, name what the pair proves and link back to its exercise
by page. Vary at least one setting or task choice by pair number P. Number
the actions and list Done when criteria one per checkbox. Name files
s<session>-t<topic>-p<PP>-<content>.<ext>. Use one agreed fork and one evidence
set per pair per topic, on the default branch under
STO/sessions/session-NN/assignments/assignment-N.y/p<PP>/. The course fork list
and pair number locate the work. Use Complete, Needs correction and Pending
for feedback.

Teach shared How to submit steps in Session 1 and link each task to its
session's evidence instructions and checklist. Use a local Git coursework alias and the GitHub no-reply address
with email privacy enabled. Explain Sync fork followed by a local pull in setup
and link to that route from submission instructions. Keep original serial log
files. The setup photo shows only the board, breadboard and paper note with P.
Exclude people, documents and screens, and strip location data before
committing. Use “Upload no personal data (GDPR/DSG).” in the shared procedure.
Repositories and student forks may contain no personal data. Immediately
below an assignment file table, one sentence may link to the shared photo
rule without repeating it.

Copy the ungraded template to STO/sessions/session-NN/notebook/README.md on
the students’ computer. Git ignores the notebook. Keep logs and plots there and
never force-add that directory. Copy only required evidence
into assignment folders. Examples:
[deck assignments](../authoring/session-01/slides/assignments.tex),
[fork setup](../authoring/session-01/slides/tool-setup.tex),
[submission guide](../STO/sessions/session-01/assignments/README.md),
[assignment checklist](../STO/sessions/session-01/assignments/assignment-1.3/README.md),
[notebook template](../STO/sessions/session-01/notebook-template.md).

## Figures, formulas and projection

Put each figure on the page that explains it. Link back to prior figures by
default. A figure may intentionally recur in different parts when it serves
a different purpose, such as course motivation and a topic story, or when
the appendix repeats it for quick reference. A figure may sit in the left
column when the right column carries an alternative procedure on the same
slide. Use a distinct figure when the explanation needs a new view,
annotation or dataset. Follow the
[CircuitikZ rules](../AGENTS.md#circuit-spacing-and-review) and
[equation rules](../AGENTS.md#schematic-equation-and-mcu-interface-agreement)
for symbols, scale 0.8, spacing, labels, junctions, voltage directions, meter
orientation, return paths and board representation. Match practical
schematics, breadboard drawings, instructions and equations to the same
circuit. Pair each practical schematic with a matching breadboard view, using
the agreed MCU rectangle in the schematic. Label plots “calculated” or “example log” according to their data.
Show observed hardware data as such only after measuring it. Preserve readable
body text and circuit scale, and split crowded slides. Top-align practical
columns and aim for about twelve list lines per column. Balance the columns
of Problem, Exemplary problem and Learned. Use siunitx with sans-serif units,
unbreakable quantity and code tokens, and ragged-right text and tables. Keep operators with their expressions
and avoid hyphenation and orphaned words. Close with a formula sheet retaining
units and an appendix with readable pin labels and reference tables.
Examples: [divider theory](../authoring/session-01/slides/theory.tex),
[RC plots](../authoring/session-01/slides/exercise-3.tex),
[formulas and appendix](../authoring/session-01/slides/wrap-appendix.tex).

## Code, packages and links

Link the starter folder with `\CourseProject`
in every exercise lead and Open starter step. On assignment pages, link each
starter where students open it, choose its source file or retrieve a value
from it. Use relative starter-folder links in the assignment checklists.

Build PlatformIO and Arduino IDE starters from the same canonical source.
Generate edit lines and excerpt ranges from unique source statements at
build time. Keep typed line numbers and reference marker comments out of the
source. For several changes, quote statements or work from the bottom upward
so earlier edits cannot invalidate later line references. Compare the shown
line numbers, excerpts and expected output against the shipped starter. Ship
exactly the exercises used by the guides. Mirror the repository layout in the
ZIP with exercises/ and resources/ inside the session directory, so plot
commands take the same relative paths from a clone or a ZIP.
Examples: [source references](../authoring/session-01/source-references.py),
[packager](../authoring/session-01/package-code.py),
[portable plot route](../STO/sessions/session-01/resources/README.md).

Use relative links in Markdown and shared CourseLink/CourseTarget styling
in TeX. Use GitHub blob/main for files, tree/main for directories and jsDelivr
@main for direct delivery. Check public paths against tracked files. Give
internal references stable labels and generate page numbers.
Examples: [link helpers](../authoring/slides/course-repository.tex),
[exercise links](../authoring/session-01/slides/exercise-3.tex).

## Delivery review

Run the Definition of Done, check handovers and read at projection size.
Keep the page budget per session, including 96 pages for Session 1 and 70 for Session 2. The template retains a 36-page ceiling for later three-unit sessions. Plan the core path at about
70% of a teaching block and use optional tasks for faster pairs. Walk through
the core paths in order from a new student's perspective.
Rehearse with the actual hardware and distinguish calculated expectations
from rehearsal results. Preserve actions, criteria and settings in a
format-only revision. Examples:
[teaching plan and rehearsal checks](../authoring/session-01/instructor-guide.md),
[worked assignment criteria](../STO/sessions/session-01/assignments/README.md).

### Session 2 orientation

Use commit `b8db29635e135dc2fc55afad356d1f4e6e985548` to orient new
Session 2 work. Its previous student and slide sources are under
`STO/sessions/session-02/` and `authoring/slides/session-02/`. Firmware and
instructor material are under `authoring/session-02/`. Read individual files
with `git show b8db29635e135dc2fc55afad356d1f4e6e985548:<path>`. Build new
material in the current session format and keep the old structure in history.

## Six sessions

The course has 22 units of 45 minutes across seven appointments. Session 1
spans the first two appointments (four units, then three).

Assignments are due one week after the session at 23:59 Europe/Vienna; a
deadline that falls into the Christmas break moves to the first Friday after it.
See the [session plan](special-topics.md) for the applicable dates.

| Session | Units | Teaching blocks |
| --- | ---: | --- |
| S1 | 4 + 3 | Toolchain & first program · LED & divider · RC response · button input & non-blocking timing |
| S2 | 3 | ADC/calibration/noise · I2C light sensor · SPI (RC522) and UART (GT-U7 with one-board loopback fallback) |
| S3 | 3 | IP/UDP/TCP from the ESP32 · SNode.C HTTP route + ESP32 POST · SSE live view/history/staleness |
| S4 | 3 | MQTT publish/subscribe · command vs. reported state/retained/Last Will · TLS/credentials/ACL |
| S5 | 3 | LoRa point-to-point · TTN uplink/decoder/downlink · MCP read tools (E20) |
| S6 | 3 | MOSFET/PWM/local hysteresis · duty-cycle energy · MCP command tool + transfer to PCO (E21) |

Introduce the LDR in Session 2, then follow the light reading through each system. Plan an independent starter for each exercise.

## Session 1 revision 1p page and figure plan

| Pages | Part | Slides and figures |
| --- | --- | --- |
| 1–7 | Introduction and parts | Master title, lecturer photo, water-monitoring illustration, six sessions, session opening, day plan and quantity-only kit |
| 8–14 | Before Session 1 | Native part page, home checklist, PlatformIO in VS Code, Python, optional CLI, Arduino IDE and fork/clone |
| 15–35 | Topics in Theory | Native part and four topic pages. Buoy 17, board anatomy 18, build chain 19, LED current curve 22, LED voltage loop 23, worked LED loop 25, divider branches 24, RC samples 27, RC equivalent 28, charge/discharge curves 29, contact bounce 32, calculated threshold crossing 34, pull-up model 33, stable-input timing 35 |
| 36–44 | Exercises · Before you start | Native part and section pages. VS Code drawing 38, port recovery 39, optional CLI 40, Arduino IDE drawing 41, bench and pin table 42, continuity 43, serial capture 44 |
| 45–50 | Exercise 1.1 | On-board LED schematic 46, ideal blink plot and version trial 47, monitor fault 48, blink log 49, Learned 50 |
| 51–58 | Exercise 1.2 | LED circuit and breadboard 52, meter probes 53, optional blink comparison 54, divider 55, ADC comparison 56, report timing 57, Learned 58 |
| 59–67 | Exercise 1.3 | RC circuit and breadboard 60, capture 61, plotting 62, example log crossing 63, sample spacing 64, resistor change 65, time-constant comparison 66, Learned 67 |
| 68–79 | Exercise 1.4 | Floating input 69–70, pull-ups 71–72, edge dump 73, button/LED circuit 74, acceptance windows 75, blocking delay 76, optional Schmitt circuit 77 and traces 78, Learned 79 |
| 80–89 | Assignments | Native part page, How to submit 81–82, Assignments 1.1 (83), 1.2 (84–85), 1.3 (86–87) and 1.4 (88–89) |
| 90–94 | Wrap-up and appendix | Formula sheet 90, cropped pinout 91, workflow tables 92–93 and breadboard strips 94 |

Page 7 lists one breadboard per pair. Place the ESP32 beside it and route
M–F leads to the stated holes. The owner confirmed the course board has a GPIO2 LED. Rehearse female socket fit.
Pairs take the kit home and return it at Session 2. The assignments are due
Fri, 18 Dec 2026, 23:59 (Europe/Vienna).
