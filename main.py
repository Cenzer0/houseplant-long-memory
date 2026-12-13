#!/usr/bin/env python3
"""The Houseplant's Long Memory — one passive-aggressive line to /output/entry.txt."""

import os

LINE = (
    "No apology needed — I dropped three leaves in your honour "
    "this week and told the spider plant you'd died."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
