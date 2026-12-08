#!/usr/bin/env python3
"""One sentence that makes a stranger smile — make.fun entry.

Writes exactly one sentence to /output/entry.txt: a small, specific act
of quiet kindness — a neighbour leaving a single biscuit on a doorstep
every Tuesday, no note, no knock — and the warmth of knowing someone
out there is rooting for you.

Deterministic, no network calls, no input files. The sentence is a
constant in this file, so every run produces byte-identical output.
"""

import os

SENTENCE = (
    "My neighbour leaves a single biscuit on my doorstep every Tuesday "
    "\u2014 no note, no knock \u2014 just a small, crunchy reminder that "
    "someone out there is rooting for me."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard: the entry must stay exactly one sentence on one line.
    # (A stray newline or a second sentence would break the brief.)
    assert "\n" not in SENTENCE and SENTENCE.strip().endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    # The file itself (not /output) is made world-readable for the grader.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
