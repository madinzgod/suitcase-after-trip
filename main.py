"""A tired suitcase speaks after the trip.

Version 2: the mugs got protection. The socks got me.
"""

import os

LINE = "I carried three souvenir mugs and your dirty socks; only the mugs got bubble wrap."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
