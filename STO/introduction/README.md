# Course introduction

**Goal.** Understand the course and make a working copy before class.

1. Open the [course overview](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/introduction/course-overview.pdf) for Volker Christian, an example PCO system and the six STO sessions across seven appointments.
2. Open the [workshop guide](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/introduction/workshop-guide.pdf) for the exercise and assignment workflow.
3. Set up [your working copy](#get-the-material-from-github) before class.
4. Choose the current session from the [session index](../sessions/README.md). It lists appointment dates, times and published deadlines.

## Before Session 1

**Goal.** Build Blink successfully on the laptop you will bring to class.

1. Install [PlatformIO in VS Code](../sessions/session-01/setup.md#install-and-check-your-toolchain); Arduino IDE is the alternative and PlatformIO CLI is optional.
2. Create [your fork](#get-the-material-from-github).
3. Clone your fork.
4. [Build the supplied Blink program](../sessions/session-01/setup.md#build-and-run-the-same-blink-program); building needs no connected board.
5. Check Python 3 for plotting the capacitor response.
   - a. **Windows.** Run:

     ~~~powershell
     py --version
     ~~~

     → Expect: Python 3 and its version.

   - b. **macOS.** Run:

     ~~~sh
     python3 --version
     ~~~

     → Expect: Python 3 and its version.

   - c. **Linux.** Run:

     ~~~sh
     python3 --version
     ~~~

     → Expect: Python 3 and its version.

5. Open [Session 1](../sessions/session-01/README.md).
6. Bring your board, a data-capable USB-C cable and the laptop on which you built Blink.

## Get the material from GitHub

**Goal.** Use a GitHub fork and clone that belong to you.

1. Sign in to GitHub.
2. Open the [course repository](https://github.com/VOC-FH/STO-PCO).
3. Choose **Fork**.
4. Select your account as the owner.
5. Click **Create fork**; a fork is your copy on GitHub.
6. Open **Code → HTTPS** on your fork.
7. Copy its URL.

   → Expect: Your username is the repository owner.

8. Install [Git](https://docs.github.com/en/get-started/git-basics/set-up-git) if needed.
9. Open a terminal in your chosen parent directory.
10. Clone your fork using its copied HTTPS URL.

    ~~~sh
    git clone <fork HTTPS URL>
    ~~~

    → Expect: Git creates your local copy.

11. Enter the cloned directory.
12. Check the remote.

    ~~~sh
    git remote -v
    ~~~

    → Expect: `origin` points to your fork.

13. Start at the root README.
14. Open **STO → Sessions**.
15. Edit the examples in the clone without moving their files.
16. Build the examples in that clone.

    → Expect: The clone includes PDFs, complete projects, board images and pinout, circuit sources and the plot script, with no PDF build required.

[GitHub’s fork guide](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/fork-a-repo)

### Update your fork

**Goal.** Use the current course material while preserving your work.

1. Choose **Sync fork → Update branch** on GitHub.
2. Update the clone.

   ~~~sh
   git pull
   ~~~

   → Expect: Git updates your clone or confirms it is current.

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

[Detailed update steps](../sessions/session-01/setup.md#update-your-fork)

## Submission rules

**Goal.** Use the tutorial to prepare your own reproducible evidence for each assignment.

1. Find the kit and home checklist at the start of the [Session 1 material](../sessions/session-01/README.md).
2. Open Before you start after Topics 1.1–1.4 and the break.
3. Follow the numbered steps for Exercises 1.1–1.4 in pairs.
4. Predict each result before you run the trial.
5. Check what happens against Expect.

   ✗ If not: Use the recovery check.
6. Copy the [notebook template](../sessions/session-01/notebook-template.md) to `STO/sessions/session-01/notebook/README.md`.
7. Keep one notebook with your ungraded notes and captures on your computer; Git ignores the folder.
8. Show the board and port as each partner.
9. Upload as each partner.
10. Demonstrate a predicted change as each partner.

    ✗ If not: Mark the missed run Pending with its reason.

11. Take the kit home for the assignments.
12. Prepare the required raw logs.
13. Take a setup photo showing only the board, breadboard and paper note with P; keep people, documents and screens out of frame.
14. Remove location data before committing (most phones: share without location).
15. Copy required evidence, including logs, plots, values and text, to `STO/sessions/session-NN/assignments/assignment-N.y/p<PP>/` (in Session 1, each `assignment-1.y/p<PP>/`).
16. Commit one set of files per topic in your pair’s agreed fork; upload no personal data (GDPR/DSG).
17. Push Assignments 1.1–1.4 to the fork’s default branch by Fri, 18 Dec 2026, 23:59 Europe/Vienna, as detailed in the [Session 1 submission guide](../sessions/session-01/assignments/README.md).
18. Check the files on GitHub.

    → Expect: Your lecturer finds the agreed fork in the course repository’s fork list and identifies your pair by its number in the folder and filenames.

19. Bring the kit back to Session 2.

## Feedback

| Feedback | Meaning |
| --- | --- |
| Complete | Source, results and explanation agree. |
| Needs correction | Evidence requires repair. |
| Pending | A required run or evidence is missing. |

**Grading weights:** Specified separately
