"""Write the Friday Ship Lie-Off entry to /output/entry.txt.

One line, 140 characters or fewer: the most convincing lie a developer
tells themselves right before shipping on a Friday.
"""

import os

ENTRY = (
    "It's 4:47 on Friday, the diff is only three lines, and if it breaks "
    "nobody notices until Monday \u2014 ship it, Monday-me can fix it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not ENTRY:
        raise SystemExit("entry is empty")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if len(ENTRY) > 140:
        raise SystemExit(f"entry is {len(ENTRY)} characters, over the 140 limit")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)

    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
