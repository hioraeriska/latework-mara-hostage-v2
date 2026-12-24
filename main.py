"""One-line excuse for being late to work.

Writes the entry line to /output/entry.txt (UTF-8, 1-140 chars).
"""

import os

# Beats: setup (8:12, Mara age four) -> escalation ($3 bail, boss named
# "the other hostage") -> punch ("I paid.").
SETUP = "At 8:12 Mara, age four, locked my keys in her toy oven, "
ESCALATION = "charged $3 bail, then called my boss 'the other hostage.' "
PUNCH = "I paid."
LINE = SETUP + ESCALATION + PUNCH


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
