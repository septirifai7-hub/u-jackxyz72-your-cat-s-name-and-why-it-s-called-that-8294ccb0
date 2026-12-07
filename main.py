#!/usr/bin/env python3
"""One line naming a cat and explaining the name.

Miso works three ways at once: the cat is beige like the paste, he
has a salty temperament about everything, and like miso in a soup he
quietly improves every room he settles into. The name was not chosen
for him so much as recognised in him.
"""

import os
from pathlib import Path

LINE = (
    "Miso, because he arrived beige, salty about everything, "
    "and somehow improves every room he sits in."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 280 characters, not only whitespace.
    assert 1 <= len(LINE) <= 280
    assert LINE.strip() and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
