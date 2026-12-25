"""A tired suitcase speaks after the trip.

Version 3: aspirational packing, carried both ways.
"""

import os

LINE = "You packed for someone who exercises, then made me carry the unused shoes and the evidence home."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
