# SPDX-License-Identifier: MIT
"""Gold or Bitcoin: One Line, One Year Out — make.fun bounty entry.

Writes a single line of plain text to /output/entry.txt: the pick between
gold and Bitcoin as the better store of value a year from today, and the
reason, in the entrant's own words.

Standard library only, fully deterministic: no network, no input files,
no randomness, no environment. The line is fixed in this source file.
The gate requires 1-140 characters of UTF-8 text, a single line, and the
asserts in main() enforce that before anything is written.
"""

import os

ENTRY = (
    "Gold: central banks bought 1,000+ tonnes a year since 2022 at any "
    "price, a price-blind bid Bitcoin's ETF flows can't match, yield aside."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY, "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
