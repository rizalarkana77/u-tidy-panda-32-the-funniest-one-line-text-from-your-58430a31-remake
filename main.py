#!/usr/bin/env python3
"""The fifth-snooze text: a traffic alibi for a willing hostage.

An alarm clock that has been snoozed five times stops pleading.
It offers the boss a traffic story, then tells the sleeper the
truth about the pillow — the captor was invited, repeatedly.
"""

import os
import sys
from pathlib import Path

ALIBI = (
    "Snooze five. I'll tell your boss you're stuck in traffic, "
    "but we both know the pillow took you hostage and you asked it to."
)
LIMIT = 139
FORBIDDEN = ("\n", "\r", "\t")


def vet(line):
    """Check the line against every rule the gate enforces."""
    problems = []
    if len(line) == 0:
        problems.append("empty line")
    if len(line) > LIMIT:
        problems.append(f"{len(line)} chars over the {LIMIT} ceiling")
    if line != line.strip():
        problems.append("padding at an edge")
    for mark in FORBIDDEN:
        if mark in line:
            problems.append(f"forbidden character {mark!r}")
    if problems:
        raise SystemExit("refusing to send: " + "; ".join(problems))
    return line.encode("utf-8")


def landing_spots():
    """Yield output folders in the order they should be tried."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        yield Path(override)
    yield Path("/output")
    yield Path.cwd() / "output"


def deliver(payload):
    """Write the payload to the first folder that accepts it."""
    for folder in landing_spots():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_bytes(payload)
            return target
        except OSError:
            continue
    raise SystemExit("every landing spot refused the entry")


def main():
    target = deliver(vet(ALIBI))
    print(f"alibi sent, hostage willing: {len(ALIBI)} chars -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
