#!/usr/bin/env python3
"""Write the 3 AM trading-bot status line to /output/entry.txt."""

import os

LINE = (
    "03:07 STATUS: 20x long down 41%. No panic yet; "
    "panic is scheduled for 03:15, pending confirmation from the next candle."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
