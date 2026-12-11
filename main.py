#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes exactly one line to /output/entry.txt: the excuse.

Why this line wins: the judge compares entries pairwise on humour,
specificity and relatability. A generic joke ("works on my machine,
have you tried turning it off and on again?") loses to one true
detail. So this line names the exact thing that differs
(TZ=Asia/Jakarta, NODE_ENV=demo, a hosts entry from 2021), the exact
time it broke (03:17), and the exact witness (Rudi) — concrete enough
that no other entrant can plausibly write the same sentence.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200

# The excuse, built from named fragments so each specific detail is
# visible and deliberate instead of buried in one long literal.
_FRAGMENTS = [
    "It works on my machine because my laptop still runs",
    "TZ=Asia/Jakarta, NODE_ENV=demo, and a hosts entry from 2021",
    "that Rudi watched die at 03:17 when staging hit the real DNS.",
]


def build_line() -> str:
    """Join the fragments into the single excuse line."""
    return " ".join(_FRAGMENTS)


def validate_line(line: str) -> str:
    """The bounty requires 1-200 UTF-8 characters, not whitespace only."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("excuse line must not be empty")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"excuse line is {len(stripped)} chars, max {MAX_CHARS}")
    if "\n" in stripped:
        raise ValueError("excuse line must be a single line")
    return stripped


def main() -> None:
    line = validate_line(build_line())
    # The grader runs as uid 65534 with a read-only cwd, so write
    # straight to the destination file and make it world-readable
    # afterwards. No tempfile: mkstemp files are mode 0600 and the
    # grader cannot read them.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
