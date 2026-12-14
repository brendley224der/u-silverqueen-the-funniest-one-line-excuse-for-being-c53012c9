#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late -- make.fun entry (program/v1).

Writes one short excuse for being late to /output/entry.txt.
Pure standard library, fully deterministic: the same line every run.

Why this line: it starts with the most believable defence there is
("I left early"), then undercuts it with two specific, visual trips
back inside -- the second one for a badge that was around the
speaker's neck the whole time. Dry, warm, self-deprecating, and
exactly the sort of thing a real person would text a boss.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I left early, then went back twice: "
    "once for my keys, once for the badge already around my neck."
)


def main():
    # Gate guard: the sealed scorer only accepts 1-140 characters.
    if not 1 <= len(EXCUSE) <= 140:
        raise ValueError("excuse must be 1-140 characters, got %d" % len(EXCUSE))
    if "\n" in EXCUSE:
        raise ValueError("excuse must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
