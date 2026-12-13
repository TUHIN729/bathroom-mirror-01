#!/usr/bin/env python3
"""Write one short bathroom-mirror note to /output/entry.txt."""

import os

NOTE = "Morning! Saved you cake behind the spinach — Dad never looks there. You're welcome."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
