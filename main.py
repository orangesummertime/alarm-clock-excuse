#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Entry for make.fun bounty u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.
Writes one short line — the funniest excuse an alarm clock gives for
failing to wake its owner — to /output/entry.txt (1-100 UTF-8
characters, per the bounty gate).
"""

import os

LINE = (
    "I rang for forty minutes. Your cat answered, said you were "
    "busy dreaming, and hung up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
