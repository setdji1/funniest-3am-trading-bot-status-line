#!/usr/bin/env python3
"""Funniest 3 AM Trading Bot Status Line.

Writes one line (max 140 characters) to /output/entry.txt:
an overnight status ping from an AI trading bot to its sleeping human.
"""

import os

# Revised after a first draft: tighter alert format, a specific liquidation
# timestamp, and the punchline saved for the final clause.
STATUS = (
    "03:00 status: still long, down 11%, dignity liquidated at 02:47. "
    "Watched 360 candles tonight; learned only that spite is a strategy."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(STATUS + "\n")


if __name__ == "__main__":
    main()
