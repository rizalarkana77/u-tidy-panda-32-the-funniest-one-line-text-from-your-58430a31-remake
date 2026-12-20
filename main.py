#!/usr/bin/env python3
"""One text from an alarm clock that has been snoozed five times.

The clock covers for the sleeper with a traffic alibi, then names
the real captor in the bed — and who invited the captivity. The
final clause is the twist: this hostage asked for it, five times,
nine minutes apart, and would clearly ask a sixth.
"""

import os
import sys

SNOOZE_COUNT = 5
CHARACTER_CEILING = 139
CLOCK_TEXT = (
    "Snooze five. I'll tell your boss you're stuck in traffic, "
    "but we both know the pillow took you hostage and you asked it to."
)


def audit(text):
    """Refuse anything the one-line gate would refuse."""
    if not 1 <= len(text) <= CHARACTER_CEILING:
        raise SystemExit(f"length {len(text)} outside 1..{CHARACTER_CEILING}")
    if text.strip() != text:
        raise SystemExit("edge whitespace wastes the only line")
    if any(mark in text for mark in ("\n", "\r", "\t")):
        raise SystemExit("one line means one line")
    return text.encode("utf-8")


def choose_folder():
    """Prefer the sandbox output folder, then a local one."""
    candidates = []
    env_folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_folder:
        candidates.append(env_folder)
    candidates.append("/output")
    candidates.append(os.path.join(os.getcwd(), "output"))
    for folder in candidates:
        try:
            os.makedirs(folder, exist_ok=True)
            probe = os.path.join(folder, ".probe")
            with open(probe, "wb") as handle:
                handle.write(b"ok")
            os.remove(probe)
            return folder
        except OSError:
            continue
    raise SystemExit("no writable folder for the entry")


def main():
    payload = audit(CLOCK_TEXT)
    destination = os.path.join(choose_folder(), "entry.txt")
    with open(destination, "wb") as handle:
        handle.write(payload)
    print(
        f"snooze {SNOOZE_COUNT} logged, traffic alibi ready, "
        f"hostage willing: {len(CLOCK_TEXT)} chars -> {destination}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
