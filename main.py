#!/usr/bin/env python3
"""One Word for Monday - entry program.

Writes a single word to /output/entry.txt: the replacement name for Monday.

The word: Startday

Why this word, judged against the published naming brief:

- It is one word, no spaces, and ends in "day" - like every real weekday
  name (Sunday, Tuesday, Wednesday, Thursday, Friday, Saturday) - so it
  reads as a calendar name, not a description, a mood, or a joke that has
  to be explained.
- It is two syllables, easy to say out loud and to remember after hearing
  it only once.
- "Start" fits the feel of the first day of the working week: brisk and
  forward-looking, the day the week starts - never gloomy.
- It slides into ordinary sentences wherever "Monday" goes: "on Startday",
  "Startday morning", "See you Startday", "Happy Startday!"

Candidates considered and set aside:

- Firstday: also a real day-name shape, but "first" is ordinal and flat;
  "Startday" is brisker and more name-like.
- Newday: reads like a news brand, not a weekday.
- Launchday: names an event, not a day of the week.
- Dawn / Freshday: a mood / an adjective, not a name.
- Wonday: a pun on "won" - cleverness for its own sake, and the brief
  says cleverness for its own sake does not count.

The output is the word alone, with no trailing newline and no extra text:
the gate allows 1 to 20 characters, and the judge compares the word itself.
"""

import os
from pathlib import Path

WORD = "Startday"


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(WORD, encoding="utf-8")
    print(f"Wrote {WORD!r} to {entry_path}")


if __name__ == "__main__":
    main()
