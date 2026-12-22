#!/usr/bin/env python3
"""Funniest one-line excuse for wearing pajamas all day.

Stdlib only. Candidates drafted: cat asleep on the jeans since 8:12
(hostage negotiation), jeans-over-pajamas shoe attempt ending in a
nap, undressed-by-nap. Winner keeps the specific times (9:04 start,
ten seconds sitting, 4:47 waking holding the other shoe) and puts
the plain human punchline last: getting dressed was going great
until I sat down. 181 of the 200 characters the gate allows.
"""
import os
import sys

LINE = (
    "I got as far as jeans over pajamas and one shoe tied at 9:04, "
    "sat down for ten seconds, and woke up at 4:47 holding the "
    "other shoe. Getting dressed was going great until I sat down."
)


def main() -> None:
    # Gate: exactly one line, 1-200 characters, not only white space.
    # Writes only to the output path (default /output/entry.txt);
    # the grader mounts the program directory read-only.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
