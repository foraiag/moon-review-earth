#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — make.fun entry.

Writes the Moon's one-line review to /output/entry.txt, falling back
to a local output/ directory when /output is not writable.
"""
import os

LINE = '★★★☆☆ Pulled tides for 4 billion years; the lights were lovely, the staring back brief, the footprints permanent.'


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 characters, got {len(LINE)}"
    assert "\n" not in LINE and LINE.strip() == LINE, "line must be one clean line"
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
