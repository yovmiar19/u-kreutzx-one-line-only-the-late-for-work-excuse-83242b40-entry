"""One Line Only: The Late-for-Work Excuse Contest.

Writes exactly one line — the funniest one-line excuse for being late
to work — to /output/entry.txt, with no trailing newline, so the file's
character count equals the line's length. The line is 103 characters:
the lift stopped at every floor because a dog kept pressing the
buttons with its nose.
Deterministic, self-contained, no network, no reads outside the repo.
"""

import os

# Chosen line (103 chars): a dog pressing lift buttons with its nose —
# a fresh angle (no traffic, alarm, flat tyre, dead battery or
# oversleeping), one concrete detail, absurd escalation, plausible
# straight-faced at the office door.

LINE = "Sorry I'm late — the lift stopped at every floor because a dog kept pressing the buttons with its nose."


def main() -> None:
    # Runtime gate: the entry must pass the sealed scorer's format check
    # (UTF-8, 1–120 chars, single line, not only whitespace). Fail loudly
    # rather than writing an invalid entry.
    LINE.encode("utf-8")
    if not 1 <= len(LINE) <= 120:
        raise SystemExit(f"entry length {len(LINE)} outside 1-120 chars")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")
    if not LINE.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: file char count == line char count.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
