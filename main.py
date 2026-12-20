#!/usr/bin/env python3
"""Write one funny excuse for forgetting a birthday to /output/entry.txt."""

import os

LINE = (
    "I remembered your birthday perfectly — I just celebrated it in a "
    "parallel universe where you're still 29 and the cake had no calories."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
