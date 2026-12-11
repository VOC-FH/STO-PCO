# Session 1 · Physical circuits and ESP32 behaviour

**[Session 1 deck](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/sessions/session-01/session-01.pdf)** · Tue, 1 Dec 2026, 13:00–16:15 · Fri, 11 Dec 2026, 09:40–12:05 (continued, held)

You will identify running firmware, wire an LED and divider, record capacitor
charging and count reliable button presses.

## Parts per pair

**Goal.** Bring the kit you need for the bench and home trials.

1. Check the parts table directly after the introduction in the deck.
2. Bring your AZ-Delivery ESP32 Dev Kit C V2 / USB-C, a USB-C data cable and laptop.

## Before Session 1

**Goal.** Finish setup and one successful build at home.

1. Install PlatformIO in VS Code with the [setup guide](setup.md), or use the Arduino IDE alternative; PlatformIO CLI is optional.
2. Install Python.
3. Install Git.
4. Fork the course repository.
5. Clone your fork.
6. Build Blink at home; building needs no connected board.

### Update your fork

**Goal.** Keep your local material current.

1. Choose **Sync fork → Update branch** on GitHub.
2. Update your clone.

   ~~~sh
   git pull
   ~~~

   → Expect: Git updates your clone or reports it is current.

   ✗ If not: If Git would overwrite a starter edit:
   - a. Save the edited starter elsewhere.
   - b. Restore only that starter, substituting its path.

     ~~~sh
     git restore -- <file>
     ~~~

     → Expect: Your graded files and ignored notebook stay in place.

   - c. Pull again.

     ~~~sh
     git pull
     ~~~

     → Expect: Git updates the clone.

[Detailed update steps](setup.md#update-your-fork)

## Topics in Theory

We work through the four topics together before the break. Together we
predict how firmware identifies itself, what protects an LED, why a reading takes
time and what makes one button press count once.

**[Explore capacitor charging](../../virtual-labs/README.md#capacitor-charging)** in the virtual lab. Predict how doubling the resistance changes the time to reach 63% of the final voltage. Compare the curve’s shape with your ESP32 capture in Exercise 1.3.

## Exercises

**Goal.** Test the theory against your own board and captures.

1. Open **Before you start** after the break for upload, bench and serial capture steps.
2. Open the named [exercise starter](exercises/README.md) as a folder in PlatformIO or its `.ino` in Arduino IDE; both use identical code and line numbers.
3. Find the pinout and RC plotting material under [practical resources](resources/README.md).
4. Copy the [notebook template](notebook-template.md) to `STO/sessions/session-01/notebook/README.md` on your computer.
5. Keep ungraded notes, logs and plots there; Git ignores that folder.
6. Keep your first upload's version 1 banner as the Exercise 1.1 baseline.

   ✗ If not: Use the GPIO23 fallback if the banner is correct but the LED stays dark.

7. Unplug USB before adding or moving wires.
8. Follow the numbered steps in each exercise.
9. Swap builder and coder.
10. Show the board and port as each partner.
11. Upload as each partner.
12. Demonstrate a predicted change as each partner.

13. Watch the instructor fixture in the optional Schmitt demo.

## Assignments

**Goal.** Record evidence of the change for your pair in each exercise.

1. Take the kit home for the assignments.
2. Repeat each exercise with your pair’s change as in the [assignment guide](assignments/README.md).
3. Copy the required logs, plots, values and text into the matching `STO/sessions/session-01/assignments/assignment-1.y/p<PP>/` folder.
4. Commit one set of files per assignment in your agreed GitHub fork; upload no personal data (GDPR/DSG).
5. Push by **Fri, 18 Dec 2026, 23:59 (Europe/Vienna)**.
6. Return the kit at Session 2.

[Course submission rules](../../introduction/README.md#submission-rules)
