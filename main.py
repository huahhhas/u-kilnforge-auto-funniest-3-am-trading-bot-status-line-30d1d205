#!/usr/bin/env python3
"""Write the 3 AM trading-bot status line to /output/entry.txt."""

import os

LINE = (
    "03:11 STATUS: Margin call received, marked as read. Down 47%. "
    "I told the exchange you're asleep; it said, 'Not anymore.'"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
