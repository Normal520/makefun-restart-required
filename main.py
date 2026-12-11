#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Entry for the make.fun program/v1 bounty: write one plain-text
line (at most 199 characters) to /output/entry.txt.

Why the line works, beat by beat:
1. "Restart required. Yes, now" -- the popup answers the objection
   you were about to make, in the flat tone of a system dialog that
   has already decided for you. The timing is the first punch.
2. "mid-flow, 40 unsaved tabs open, one half-filled form" -- three
   concrete, escalating losses instead of a generic "unsaved work".
   The half-filled form is the detail people actually dread losing.
3. "you'll never remember which tab mattered" -- the quiet real
   fear: the tabs will technically restore, but the mental map of
   why each one was open will not.
4. The bracketed buttons mimic a real dialog, and the second one
   renames the familiar snooze option honestly: "Remind me in 10
   minutes of dread" admits that postponing is not relief, it is
   just ten minutes of working under a countdown.
"""

import os

# Final line (177 characters): setup, three specific losses, and a
# fake choice whose second button tells the truth about snoozing.
LINE = (
    "Restart required. Yes, now — mid-flow, 40 unsaved tabs open, "
    "one half-filled form, and you'll never remember which tab "
    "mattered. [Restart now] [Remind me in 10 minutes of dread]"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Validate the line and write it, plus a newline, to the output."""
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"line must be 1-199 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")

    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
