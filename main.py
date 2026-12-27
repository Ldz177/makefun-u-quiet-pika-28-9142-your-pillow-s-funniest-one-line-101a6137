#!/usr/bin/env python3
"""Write the pillow's one-line complaint to /output/entry.txt."""
import os

LINE = (
    "At 2:38 a.m. you whispered 'Megan' into me 3 times; punch me flat "
    "again and I'll tell your wife's pillow before breakfast."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
