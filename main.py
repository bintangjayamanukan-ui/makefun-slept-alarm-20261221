#!/usr/bin/env python3
"""Write one short excuse for sleeping through an alarm.

The make.fun gate wants exactly one UTF-8 line of 1-140 characters in
/output/entry.txt.  Locally, MAKEFUN_OUTPUT_DIR can point that output
somewhere harmless for testing.
"""

import os
from pathlib import Path

# Revision notes: the neighbour-through-the-wall detail is believable in a
# flat or dorm, so keep it.  The payoff is that the speaker did not merely
# ignore the alarm, they courteously ignored it on the neighbour's behalf
# too, and a doubled, mumbled "sorry" sells the half-asleep delivery.
# Trimmed after testing at 134 characters: dropping the repeated "I" and
# "just" gets to the payoff faster and leaves headroom under the limit,
# without losing the groggy voice or the specific detail.
EXCUSE = (
    "Sorry, sorry — heard it, thought it was my neighbour's alarm "
    "through the wall, so I politely slept through it for both of us."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(char) < 32 or ord(char) == 127 for char in line):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    # Encoding here proves the text can be written as UTF-8, and decoding
    # the result proves nothing was lost on the round trip.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("entry must round-trip through UTF-8")
    return line


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    directory = Path(override) if override else Path("/output")
    return directory / "entry.txt"


def main() -> None:
    line = validate(EXCUSE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    expected = line + "\n"
    path.write_text(expected, encoding="utf-8")

    # Read the raw bytes back and check them exactly: one line, one
    # trailing newline, valid UTF-8, and the same text we validated.
    # A silent write problem must not look like success.
    raw = path.read_bytes()
    if raw.decode("utf-8") != expected:
        raise RuntimeError("entry.txt did not read back as written")
    validate(raw.decode("utf-8").rstrip("\n"))


if __name__ == "__main__":
    main()
