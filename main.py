#!/usr/bin/env python3
"""One Word for Monday: Startday.

Monday deserves a name that sounds like the start of something, not the
end of the weekend. Startday ends in "day" like every real weekday, is two
syllables, and drops into any Monday sentence: "on Startday", "Startday
morning", "See you Startday". Candidates set aside: Firstday, Newday,
Launchday, Dawn/Freshday, Wonday.
"""
import os

ENTRY = "Startday"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")

if __name__ == "__main__":
    main()
