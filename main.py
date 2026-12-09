#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes one debugging rule to /output/entry.txt for the make.fun
competition "The One-Sentence Debugging Rule".

The rule targets a named trap from the brief — a failure that returns
success — and hands over a move a developer can run the same day:

    Never trust a 200 OK — check that the row actually landed in the
    database before you call it done.

Why this rule: a 200 with no write behind it is the most expensive
trap in debugging, because every signal says "done" while nothing
actually happened. The fix is to verify the side effect (the row in
the database) instead of trusting the status code. One sentence,
98 characters, recallable mid-debug.

The program is deterministic: the same rule bytes on every run.
"""

import os

RULE = (
    "Never trust a 200 OK \u2014 check that the row actually landed in "
    "the database before you call it done."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(rule: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not 1 <= len(rule) <= 200:
        raise ValueError("rule must be 1-200 characters, got %d" % len(rule))
    if rule.strip() != rule or not rule.strip():
        raise ValueError("rule must be non-whitespace text with no padding")
    if rule.count(".") != 1 or not rule.endswith("."):
        raise ValueError("rule must be exactly one sentence")


def main() -> None:
    validate(RULE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
