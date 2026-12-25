"""A tired suitcase speaks after the trip.

Version 1: sat on, then blamed for the weight.
"""

import os

LINE = "You sat on me to close me, then acted surprised I came home heavier."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
