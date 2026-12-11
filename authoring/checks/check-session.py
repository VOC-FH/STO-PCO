"""Run the v2 release checks without regenerating published course files."""

import argparse
import difflib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

from check_firmware import check_firmware
from check_links import check_links, read_pdf
from check_steps import check_steps


class CheckSession:
    def __init__(self, number):
        self.root = Path(__file__).resolve().parents[2]
        name = f"session-{number}"
        self.session = self.root / "STO/sessions" / name
        self.source = self.root / "authoring" / name
        task = os.environ.get("SESSION_CHECK_TASK", "phase-0")
        if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]*", task):
            raise ValueError(f"Invalid SESSION_CHECK_TASK: {task}")
        self.build = Path("/tmp/codex/build/STO-PCO-planing") / task / name
        self.artifacts = Path("/tmp/codex/artifacts/STO-PCO-planing") / task / name
        self.build.mkdir(parents=True, exist_ok=True)
        self.artifacts.mkdir(parents=True, exist_ok=True)
        self.tracked = set(subprocess.check_output(
            ["git", "ls-files", "-z"], cwd=self.root, text=True
        ).split("\0")) - {""}
        self.errors = []

    @property
    def paths(self):
        return self.session, self.source, self.build, self.metadata

    def tracked_file(self, path):
        return path.is_file() and path.relative_to(self.root).as_posix() in self.tracked

    def check(self, condition, message):
        if not condition:
            self.errors.append(message)
        return bool(condition)

    def run(self, args, label, cwd=None, env=None):
        log = self.build / f"{label}.log"
        try:
            result = subprocess.run(
                args, cwd=cwd or self.root, env=env, text=True, errors="replace",
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
            )
            log.write_text(result.stdout)
            self.check(result.returncode == 0, f"{label} exited {result.returncode}; see {log}")
            print(f"{label}: {'PASS' if result.returncode == 0 else 'FAIL'}", flush=True)
            return result.stdout
        except OSError as error:
            self.check(False, f"{label}: {error}")
            return ""

    def verify(self, number, baseline):
        self.metadata = json.loads((self.source / "session.json").read_text())
        name = self.source.name
        tex = self.build / "tex"
        published = self.session / f"{name}.pdf"
        rendered = tex / published.name
        self.run(["make", "build-session", f"N={number}", f"SESSION_BUILD={tex}"], "latex")
        for path in [published, rendered]:
            if self.check(path.is_file(), f"Missing PDF: {path}"):
                info = self.run(["pdfinfo", path], f"pdfinfo-{'published' if path == published else 'built'}")
                pages = re.search(r"^Pages:\s+(\d+)", info, re.M)
                if self.check(pages is not None, f"Could not read page count: {path}"):
                    print(f"{path.name}: {pages[1]}/{self.metadata['page_budget']} pages")
                    self.check(int(pages[1]) <= self.metadata["page_budget"], f"Page budget exceeded: {path}")
        log = tex / f"{name}.log"
        if self.check(log.is_file(), f"Missing LaTeX log: {log}"):
            self.check(not re.search(r"Overfull \\[hv]box", log.read_text(errors="replace")),
                       f"Overfull box in {log}")

        md = {self.root / p for p in self.tracked if Path(p).name.lower() == "readme.md"}
        md.update(p for p in [self.session / "setup.md", self.session / "notebook-template.md"]
                  if self.check(self.tracked_file(p), f"Missing or untracked guide: {p}"))
        course = self.root / "STO/introduction"
        pdfs = [published, course / "course-overview.pdf", course / "workshop-guide.pdf"]
        for path in pdfs:
            self.check(self.tracked_file(path), f"Missing or untracked PDF: {path}")
        check_links(self, md, pdfs, rendered)
        check_steps(self, md, rendered)
        if int(number) >= 2:
            check_successive_deck(self, published, rendered)
        check_firmware(self)
        self.check_ignore(number)
        if baseline:
            self.compare(baseline, md, published, rendered)

    def check_ignore(self, number):
        for relative, expected in [
            ("notebook/README.md", 0), (f"assignments/assignment-{int(number)}.1/p03/s{number}-t01-p03-test.log", 1)
        ]:
            path = self.session / relative
            status = subprocess.run(["git", "check-ignore", "--no-index", "-q", path], cwd=self.root).returncode
            self.check(status == expected, f"Incorrect gitignore rule for {path}")

    def compare(self, baseline, md, published, rendered):
        baseline = subprocess.check_output(
            ["git", "rev-parse", "--verify", f"{baseline}^{{commit}}"], cwd=self.root, text=True
        ).strip()
        paths = {p for p in md if p.is_relative_to(self.session)}
        for path in ["README.md", "STO/README.md", "STO/sessions/README.md", "STO/introduction/README.md"]:
            paths.add(self.root / path)
        paths.update((self.source / "firmware").rglob("*.*"))
        for folder in [self.session, self.source / "firmware"]:
            paths.update(self.root / p for p in subprocess.check_output(
                ["git", "ls-tree", "-r", "--name-only", baseline, "--", folder.relative_to(self.root)],
                cwd=self.root, text=True,
            ).splitlines() if Path(p).suffix in {".md", ".cpp", ".h", ".ino", ".ini", ".py", ".csv"})
        diffs = []
        unexpected = []
        prior_deck = self.build / "baseline.pdf"
        paths.update((self.root / "STO/introduction" / name)
                     for name in ("course-overview.pdf", "workshop-guide.pdf"))
        for path in sorted(paths | {published}):
            key = path.relative_to(self.root).as_posix()
            previous = subprocess.run(
                ["git", "show", f"{baseline}:{key}"], cwd=self.root, capture_output=True, check=False
            )
            if path.suffix == ".pdf" and previous.returncode == 0 and path.is_file():
                prior_deck.write_bytes(previous.stdout)
                before = pdf_lines(prior_deck)
                after = pdf_lines(rendered if path == published else path)
                if baseline.startswith("8876e6b") and path == published:
                    self.check(pdf_lines(path) == after,
                               "Session 1 tracked and rebuilt PDF text differ")
            else:
                before = previous.stdout.decode(errors="replace").splitlines()
                after = path.read_text(errors="replace").splitlines() if path.is_file() else []
            delta = list(difflib.unified_diff(before, after, f"{baseline[:7]}:{key}", key, lineterm=""))
            diffs.extend(delta)
            approved = baseline.startswith("8876e6b") and approved_reference_change(key, before, after)
            if delta and baseline.startswith("8876e6b") and not approved:
                approved = self.approved_schedule_release(key, after, prior_deck)
            if delta and not approved:
                unexpected.append(key)
        artifact = self.artifacts / "content-equivalence.diff"
        artifact.write_text("".join(f"{line}\n" for line in diffs))
        self.check(not unexpected, f"Unexpected content changes in {', '.join(unexpected)}; review {artifact}")
        if diffs and not unexpected:
            print(f"Content equivalence: only the approved course changes; see {artifact}")


    def approved_schedule_release(self, key, after, prior_deck):
        """Compare the schedule revision against the previous publication."""
        changes = SCHEDULE_CHANGES.get(key)
        checklist = re.fullmatch(r"STO/sessions/session-01/assignments/assignment-1\.[1-4]/README\.md", key)
        approved = False
        if changes is not None or checklist:
            previous = subprocess.check_output(["git", "show", f"a0247ce:{key}"], cwd=self.root)
            if key.endswith(".pdf"):
                prior_deck.write_bytes(previous)
                before = pdf_lines(prior_deck)
                original, result = " ".join(before), " ".join(after)
                if key == "STO/introduction/course-overview.pdf":
                    # Poppler can group the four labels ahead of their topic text.
                    for n in range(1, 5):
                        original = original.replace(f" {n} Topic 1.{n} ·", f" Topic 1.{n} ·", 1)
                    result = result.replace(" 1 2 3 4 Topic 1.1 ·", " Topic 1.1 ·", 1)
            else:
                original, result = previous.decode().rstrip("\n"), "\n".join(after)
            expected = original
            if checklist:
                title, body = original.split("\n\n", 1)
                expected = f"{title}\n\n**Deadline.** {NEW_SESSION_ONE_DEADLINE}.\n\n{body}"
            else:
                for old, new in changes:
                    expected = expected.replace(old, new)
            approved = expected == result
        return approved


NEW_SESSION_ONE_DEADLINE = "Fri, 18 Dec 2026, 23:59 (Europe/Vienna)"
DEADLINE_CHANGE = ("Thu, 10 Dec 2026, 23:59", "Fri, 18 Dec 2026, 23:59")
FIRST_APPOINTMENT = "Tue, 1 Dec 2026, 13:00–16:15"
SECOND_APPOINTMENT = "Fri, 11 Dec 2026, 09:40–12:05 (continued, held)"
OVERVIEW_CHANGES = (
    ("what you see on a pin. 4 2", "what you see on a pin. 7 2"),
    ("You have 19 units of 45 minutes, or 14 hours and 15 minutes, with breaks in addition.",
     "You have 22 units of 45 minutes, or 16 hours and 30 minutes, with breaks in addition. "
     "Session 1 spans two of the seven appointments."),
)
LATER_APPOINTMENTS = (
    ("Fri, 11 Dec 2026 | 09:40–12:05", "Tue, 15 Dec 2026 | 13:00–15:25"),
    ("Tue, 15 Dec 2026 | 13:00–15:25", "Thu, 14 Jan 2027 | 09:40–12:05"),
    ("Thu, 14 Jan 2027 | 09:40–12:05", "Tue, 19 Jan 2027 | 13:00–15:25"),
    ("Tue, 19 Jan 2027 | 13:00–15:25", "Tue, 26 Jan 2027 | 09:40–12:05"),
    ("Tue, 26 Jan 2027 | 09:40–12:05", "Tue, 2 Feb 2027 | to be announced"),
)
OVERVIEW_TITLES = (
    "Sensor interfaces and trustworthy measurements",
    "Networks, services, and data presentation",
    "Messaging, observed state, and trusted connections",
    "Radio, LoRaWAN, and application integration",
    "Actuation, energy, and design choices",
)
SCHEDULE_CHANGES = {
    "README.md": (
        ("6: first 4 units, then 5 sessions of 3 units | 19 | 14 h 15 min",
         "6 over 7 appointments: first 4 units, then 6 appointments of 3 units | 22 | 16 h 30 min"),
        ("The six STO sessions run from 1 December 2026 to 26 January 2027.",
         "The six STO sessions run from 1 December 2026 to 2 February 2027. "
         "Session 1 spans the first two appointments."),
    ),
    "STO/README.md": (
        ("Across six sessions you move", "Across six sessions and seven appointments (22 units) you move"),
    ),
    "STO/introduction/README.md": (
        DEADLINE_CHANGE,
        ("and the six STO sessions.", "and the six STO sessions across seven appointments."),
        ("from the [session index](../sessions/README.md).",
         "from the [session index](../sessions/README.md). It lists appointment dates, times and published deadlines."),
    ),
    "STO/sessions/README.md": (
        ("Tue, 1 Dec 2026 | 13:00–16:15",
         "Tue, 1 Dec 2026<br>Fri, 11 Dec 2026 (continued, held) | 13:00–16:15<br>09:40–12:05"),
        *reversed(LATER_APPOINTMENTS),
        ("\n\n**[Electricity through water]",
         "\n\n**Assignment deadlines (23:59 Europe/Vienna).** Session 1: Fri, 18 Dec 2026. "
         "Session 2: Fri, 8 Jan 2027.\n\n**[Electricity through water]"),
    ),
    "STO/sessions/session-01/README.md": (
        (" · 1 December 2026", f" · {FIRST_APPOINTMENT} · {SECOND_APPOINTMENT}"),
        DEADLINE_CHANGE,
    ),
    "STO/sessions/session-01/assignments/README.md": (DEADLINE_CHANGE,),
    "STO/sessions/session-01/session-01.pdf": (
        ("1 December 2026", "1 and 11 December 2026"),
        DEADLINE_CHANGE,
        *OVERVIEW_CHANGES,
    ),
    "STO/introduction/course-overview.pdf": (
        *OVERVIEW_CHANGES,
        ("4 units / 180 minutes", f"7 units / 315 minutes {FIRST_APPOINTMENT} {SECOND_APPOINTMENT}"),
        *((f"{title} 3 units / 135 minutes",
           f"{title} 3 units / 135 minutes {appointment.replace(' | ', ', ')}")
          for title, (_, appointment) in zip(OVERVIEW_TITLES, LATER_APPOINTMENTS, strict=True)),
    ),
    "STO/introduction/workshop-guide.pdf": (
        DEADLINE_CHANGE,
        ("1. Choose your session.", "1. Choose your session and check its dates."),
        ("27. Bring the kit back to Session 2.",
         "27. Check the session index for later deadlines. 28. Bring the kit back to Session 2."),
    ),
}


def approved_reference_change(key, before, after):
    """Keep the Session 1 baseline strict while reviewing approved course deltas."""
    if key == "STO/sessions/session-01/setup.md":
        approved = approved_fork_split(before, after)
    elif key == "STO/introduction/README.md":
        expected = []
        for line in before:
            if line == "2. Create and clone [your fork](#get-the-material-from-github).":
                expected.extend(["2. Create [your fork](#get-the-material-from-github).", "3. Clone your fork."])
            elif line.startswith("3. [Build the supplied Blink program]") or line.startswith("4. Check Python 3 for plotting"):
                expected.append(f"{int(line[0]) + 1}{line[1:]}")
            else:
                expected.append(line)
        approved = after == expected
    elif key == "STO/sessions/README.md":
        old = "[Session plan](../../planning/special-topics.md#sto-session-02)"
        new = "**[Session 2 material](session-02/README.md)** · **[Session deck](session-02/session-02.pdf)**"
        planned = [line.replace(old, new) if line.startswith("| 2 — ") else line for line in before]
        available = [line.replace("| Planned |", "| Available |") if line.startswith("| 2 — ") else line
                     for line in planned]
        approved = after in (planned, available)
    elif key == "STO/introduction/course-overview.pdf":
        approved = (approved_session_two_summary(before, after)
                    or approved_session_two_summary(revised_cover_and_intro(before, 16, overview=True), after))
    elif key == "STO/introduction/workshop-guide.pdf":
        approved = after == revised_cover_and_intro(before, 3)
    elif key == "STO/sessions/session-01/session-01.pdf":
        approved = after == revised_cover_and_intro(before, 94, overview=True)
    else:
        approved = False
    return approved


def revised_cover_and_intro(lines, physical_pages, *, overview=False):
    """Match the cover count and the two deleted lines on the shared overview."""
    expected = lines.copy()
    old_count = f"{physical_pages - 1} Pages"
    task = ["Goal. Arrive ready to build.", "1. Complete the home setup."]
    if old_count in expected:
        expected[expected.index(old_count)] = f"{physical_pages} Pages"
    if overview and task[0] in expected:
        index = expected.index(task[0])
        if expected[index:index + len(task)] == task:
            del expected[index:index + len(task)]
    return expected


def approved_session_two_summary(before, after):
    headings = ("Session 2 – Sensor interfaces", "From a sensor connection to a credible reading",
                "Session 3 – Networks and dashboards")
    if all(heading in before and heading in after for heading in headings):
        old_start, old_detail, old_end = (before.index(heading) for heading in headings)
        new_start, new_detail, new_end = (after.index(heading) for heading in headings)
        summary = [line.replace("Teaching material planned.", "Start Session 2")
                   for line in before[old_start:old_detail]]
        old_text = before[old_detail:old_end]
        new_text = after[new_detail:new_end]
        allowed = (
            ("Inspect I2C addressing,", "Read BH1750 illuminance over I2C."),
            ("Contrast SPI clocking", "Read a course badge over SPI."),
            ("The planned exercises", "Use the kit at home"),
        )
        expected = [
            new_line if any(old_line.startswith(old_prefix) and new_line.startswith(new_prefix)
                            for old_prefix, new_prefix in allowed) else old_line
            for old_line, new_line in zip(old_text, new_text)
        ]
        approved = (before[:old_start] == after[:new_start] and before[old_end:] == after[new_end:]
                    and summary == after[new_start:new_detail] and old_end - old_detail == new_end - new_detail
                    and expected == new_text)
    else:
        approved = False
    return approved


def approved_fork_split(before, after):
    original = [
        "2. Fork and clone the course repository.",
        "3. Check that origin points to your fork.",
        "4. Build [e01-blink](exercises/README.md) once at home.",
    ]
    revised = [
        "2. Fork the course repository.",
        "3. Clone your fork.",
        "4. Check that origin points to your fork.",
        "5. Build [e01-blink](exercises/README.md) once at home.",
    ]
    return any(before[i:i + len(original)] == original
               and after == before[:i] + revised + before[i + len(original):]
               for i in range(len(before)))


# Match the shared teaching pages and their earlier Session 2 variants.
GENERIC_TITLES = {
    "welcome to iot foundations",
    "introducing myself",
    "how sto prepares you for pco",
    "how sto prepares you for pco – and what you can build there",
    "six sessions at a glance",
    "fork and clone your own working copy",
    "check your tools at home",
    "install platformio in vs code",
    "install python 3",
    "install platformio for a system terminal",
    "alternative·install arduino ide and add esp32 support",
    "find the port and fix connection problems",
    "open and run in platformio for vs code",
    "open and run in arduino ide",
    "open, build, upload and monitor in vs code",
    "open, verify and upload the arduino sketch",
    "build, upload and monitor from a terminal",
    "use platformio in a terminal",
    "set up your bench",
    "check strips without power",
    "prepare the bench",
    "save serial output",
    "save the original serial output",
    "board pinout",
    "board pinout for these exercises",
    "commit, push and verify your files",
    "workflow and troubleshooting at a glance",
    "recover logs and assignment files",
    "check a breadboard or a loose resistor",
}

GENERIC_BLOCKS = {
    "Git identity or clone procedure": r"git\s+(?:config\s+user\.(?:name|email)|clone)\b",
    "photo and GitHub submission procedure": r"keep my email addresses private|gitHub settings\s*[→>]\s*emails",
    "serial log copying procedure": r"(?:copy the selection|select the output)\s+with\s+(?:ctrl|cmd)",
    "generic continuity procedure": r"check the [−+]\s*rail end.to.end",
}
TYPED_DECK_PAGE = re.compile(
    r"\bsession[~\s]+0?\d+(?:['’]s)?[~\s,:(–-]+(?:pp?\.|pages?)\s*~?\d+", re.I
)


def check_successive_deck(context, published, rendered):
    """Keep general course instructions in Session 1."""
    for path in (context.source / "slides").rglob("*.tex"):
        body = re.sub(r"(?<!\\)%[^\n]*", "", path.read_text())
        context.check(not re.search(r"\\(?:input|include)\s*\{(?:[^}]+/)?course-introduction(?:\.tex)?\}", body),
                      f"{path}: course introduction belongs in Session 1")
        context.check(not TYPED_DECK_PAGE.search(body),
                      f"{path}: use a named destination instead of a typed cross-deck page number")

    for path in (published, rendered):
        if path.is_file():
            for n, page in enumerate(read_pdf(path).pages, 1):
                lines = page.extract_text().splitlines()
                headings = {" ".join(line.lower().split()).lstrip("☀☼★ ") for line in lines[:4]}
                repeated = sorted(headings & GENERIC_TITLES)
                context.check(not repeated, f"{path}:{n}: repeated Session 1 headings {repeated}")
                content = " ".join(" ".join(lines).split())
                context.check(not TYPED_DECK_PAGE.search(content),
                              f"{path}:{n}: typed cross-deck page number")
                for name, pattern in GENERIC_BLOCKS.items():
                    context.check(not re.search(pattern, content, re.I),
                                  f"{path}:{n}: repeated Session 1 block ({name})")


def pdf_lines(path):
    output = subprocess.check_output(["pdftotext", path, "-"], text=True)
    return [" ".join(line.split()) for line in output.splitlines() if line.strip()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("session", help="two-digit session number")
    parser.add_argument("--baseline", help="compare publication text, guides and firmware with this commit")
    args = parser.parse_args()
    if not re.fullmatch(r"(?!00)\d{2}", args.session):
        parser.error("N must be a nonzero two-digit session number")
    context = CheckSession(args.session)
    try:
        context.verify(args.session, args.baseline)
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        context.check(False, str(error))
    print(f"Reports: {context.artifacts}")
    for error in context.errors:
        print(f"FAIL: {error}", file=sys.stderr)
    return bool(context.errors)


if __name__ == "__main__":
    sys.exit(main())
