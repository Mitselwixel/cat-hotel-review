#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — round 2 entry.

Writes the one-line cat hotel review to /output/entry.txt.
"""

from pathlib import Path

ENTRY = "One star. The bed was too soft, the sunbeam moved without notice, and the staff DARED to look at me. I slept in the suitcase. Never again."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 159, f"entry length {len(ENTRY)} out of range 1-159"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    OUTPUT_PATH.chmod(0o644)
    # Read-back verification: confirm the file holds exactly ENTRY + newline.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == ENTRY + "\n", "read-back mismatch in /output/entry.txt"
    print("read-back verified: /output/entry.txt matches ENTRY exactly")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
