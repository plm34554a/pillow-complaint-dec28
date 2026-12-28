#!/usr/bin/env python3
"""Your Pillow's Funniest One-Line Complaint About You.

Writes one funny sentence, spoken by the pillow to its owner, to
/output/entry.txt (UTF-8, 1-160 characters). Pure stdlib; no
network, no input.
"""

import os

# Revised for a sharper turn: the first draft listed the grievances and
# ended on the ruined cool side; this version escalates punch -> flip ->
# drool -> blame in one breath, then lands the pillow's defence as the
# punchline ("I am foam, not a therapist") — 129 characters, one sentence.
ENTRY = (
    "You punch me into shape, flip me for the cool side, drool through "
    "both, then blame me for your neck — I am foam, not a therapist."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local run without permission to create /output: fall back to cwd.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
