#!/usr/bin/env python3
"""Write the one-line review entry to /output/entry.txt (fallback ./entry.txt)."""

import os

ENTRY = (
    "Two stars: my big 2026 comeback peaked in January, "
    "when I bought gym shoes I now wear exclusively to take out the trash."
)


def main() -> None:
    # One line, one breath: setup in January, punchline at the trash bin.
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
