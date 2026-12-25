"""A tired suitcase speaks after the trip.

Version 5: sat on, stuffed, abandoned by the door. Full report.
"""

import os

LINE = "You sat on me to zip me, made me carry a snow globe home, then left me unopened by the door for a week — I know what I smell like."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
