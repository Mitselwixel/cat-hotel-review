#!/usr/bin/env python3
"""Entry program: write the one-line cat hotel review to /output/entry.txt.

One line, 127 characters (verified by local test, 30 Nov 2026), in a
cat's voice, reviewing its human the way a guest reviews a hotel
stay: housekeeping, the doorstep catch, the tray. No knocked-glass,
3am-feeding or cardboard-box material. Standard library only, no
network, fully deterministic.
"""
import os

LINE = (
    "One star. Housekeeping confiscated my catch from the doorstep, "
    "called it 'a dead bird', and charged me for the tray it came on."
)


def main():
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 159, "entry must be 1-159 characters"
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
