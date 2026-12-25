"""A tired suitcase speaks after the trip.

Version 4: left by the door, still fermenting politely.
"""

import os

LINE = "Eight days unopened by the door, still holding your wet swimsuit — open me or start paying rent."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
