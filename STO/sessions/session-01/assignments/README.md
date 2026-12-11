# Session 1 · Submit from your GitHub fork

**Goal.** Put your pair’s evidence where your lecturer can open it on GitHub.

## In class and after class

**Goal.** Use the tutorial to prepare for your own trial with a new setting.

1. Complete Exercises 1.1–1.4 using the numbered steps in the [session slides](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/sessions/session-01/session-01.pdf) after theory and the break.
2. Predict each result before you run the trial.
3. Compare it with the expected result.

   ✗ If not: Use the recovery check.

4. Copy the [notebook template](../notebook-template.md) to `STO/sessions/session-01/notebook/README.md` on your computer; Git ignores that folder, so never force-add it.
5. Show the board and port as each partner.
6. Upload as each partner.
7. Demonstrate one predicted change as each partner.

   ✗ If not: Mark a missed live check Pending with the reason.

8. Take the kit home after the exercises.
9. Use the pair number **P** assigned in class in your settings, folders, file names and photos.
10. Repeat the corresponding exercise with the change for P to collect fresh evidence.
11. Submit one set of files per pair and topic in the agreed fork by **Fri, 18 Dec 2026, 23:59 (Europe/Vienna)** for Assignments 1.1–1.4.

    → Expect: Your lecturer finds the agreed fork in the course repository’s fork list and identifies your pair by its number in the folder and file names.
12. Bring the kit back to Session 2.

## Save and submit in your fork

**Goal.** Verify that the set of files on GitHub is complete.

1. Open the root of the agreed fork's local clone in VS Code.
2. Check the remote in its terminal.

   ~~~sh
   git remote -v
   ~~~

   → Expect: Both `origin` entries point to the agreed fork.

   ✗ If not: Open the correct clone or follow the [fork and clone steps](../setup.md#fork-and-clone-your-own-working-copy).

3. Open **Settings → Emails** on GitHub before your first commit.
4. Enable **Keep my email addresses private**.
5. Copy the GitHub no-reply address.
6. Set your alias in the clone's root terminal.

   ~~~sh
   git config user.name "<coursework alias>"
   ~~~

   → Expect: The prompt returns without output.

7. Set your no-reply address in the same terminal.

   ~~~sh
   git config user.email "<GitHub no-reply address>"
   ~~~

   → Expect: The prompt returns without output.

8. Check the branch name at the bottom left of VS Code.

   → Expect: It matches the default branch on GitHub.

   ✗ If not:
   - a. Click the branch name in VS Code.
   - b. Switch to the default branch before copying evidence.

9. Open `STO/sessions/session-01/assignments/` in your clone.
10. Create `p<PP>/` inside each numbered assignment folder, such as `p03/` for pair 3.

    ✗ If not: Create the full matching path when your clone predates the numbered folders.

    | Assignment | Evidence path inside `assignments/` |
    | --- | --- |
    | 1.1 | `assignment-1.1/p<PP>/` |
    | 1.2 | `assignment-1.2/p<PP>/` |
    | 1.3 | `assignment-1.3/p<PP>/` |
    | 1.4 | `assignment-1.4/p<PP>/` |

    → Expect: For pair 03, the Blink log path is `STO/sessions/session-01/assignments/assignment-1.1/p03/s01-t01-p03-blink.log`.

11. Save the graded files in that pair folder using [Prepare your files](#prepare-your-files) for naming, photos and captures.
12. Open **Source Control** in VS Code.
13. Stage the files in that subfolder with **+**.

    ✗ If not: If a raw `.log` is missing, update your older clone to get the current `.gitignore` and check the log sits in the numbered assignment’s pair folder.

14. Enter a message such as `Submit Assignment 1.1`.
15. Click **Commit**; upload no personal data (GDPR/DSG).
16. Click **Sync Changes**.
17. Repeat for each completed assignment.
18. Open the agreed fork on GitHub.
19. Select the default branch.
20. Open the numbered assignment's pair folder.
21. Check that the required files appear and open.

    ✗ If not:
    - a. Check the selected branch.
    - b. Check **Source Control** for uncommitted changes.
    - c. Commit or push again as needed.

## Prepare your files

**Goal.** Make each run identifiable and keep the original evidence.

1. Keep tutorial captures with your local notebook.
2. Set the value for your pair in your current file using the slides’ starter defaults and original line numbers as a reference.
3. Restore a steady LED output before measuring for Assignment 1.2.
4. Restore the 20 ms window before editing the loop for Assignment 1.4.
5. Copy required logs, plots, values and text into the matching `assignment-1.y/p<PP>/` folder.
6. Name each file `s<session>-t<topic>-p<PP>-<content>.<ext>` with two digits for session, topic and pair (e.g. `s01-t01-p03-blink.log`).
7. Include a setup photo with a `-setup.jpg` or `-setup.png` suffix, showing only the board, breadboard and paper note with P; keep people, documents and screens out of frame.
8. Remove location data before committing (most phones: share without location).
9. Save serial output as a raw log or copied monitor text using the [PlatformIO and Arduino capture steps](../setup.md#save-output-you-can-evaluate).
10. Keep the banner, column headings, timestamps and status lines in the capture.
11. Copy predictions, measurements with units and explanations into `-results.md`, `-results.txt` or `-results.pdf` in the matching assignment subfolder.

## Assignment checklists

| Assignment | What to submit |
| --- | --- |
| [1.1 · Blink](assignment-1.1/README.md) | Modified source, raw blink log, and your predicted and measured periods with a short explanation |
| [1.2 · Divider and LED](assignment-1.2/README.md) | Raw divider log and both results tables, with your voltage, current and power calculations and explanations |
| [1.3 · RC response](assignment-1.3/README.md) | Raw CSV or log, SVG plot, and your time-constant calculation and explanation |
| [1.4 · Button counter](assignment-1.4/README.md) | Modified source, raw edge dump, counter log, and the table explaining your three fixes |

## Feedback

**Goal.** Read the status of your evidence.

1. Check the feedback against the table.

   | Status | Meaning |
   | --- | --- |
   | Complete | The files show the required result and the explanation matches it. |
   | Needs correction | The evidence or explanation requires revision. |
   | Pending | A required run or evidence is missing. |

   ✗ If not: For Pending, state what is missing and why.
