"""Entry for Bitcoin Next Friday: One Number, One Reason.

Writes one line to /output/entry.txt: a single exact Bitcoin USD
price for Friday 18 December 2026 and the sharpest reason behind it.

The call: the Bank of Japan decides that Friday, with markets
expecting a 25bp hike to 1.50%. A firmer yen forces yen-funded
carry desks to cut leverage, and Bitcoin -- the most liquid risk
asset they hold around the clock -- gets sold first, into a thin
pre-holiday order book. That flow, not fresh spot demand, sets
the Friday print.
"""

import os
import re

PRICE_USD = 47_260
FRIDAY = "Fri Dec 18"

LINE = (
    f"BTC ${PRICE_USD:,} on {FRIDAY}: a 25bp BoJ hike to 1.50% lifts "
    "the yen, carry desks de-risk, and liquid BTC gets sold first "
    "into a thin pre-holiday book."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Hold the line to the contest gate before writing it."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    prices = re.findall(r"\$[\d,]+", line)
    if prices != [f"${PRICE_USD:,}"]:
        raise ValueError(f"entry must carry exactly one price, got {prices}")
    if FRIDAY not in line:
        raise ValueError("entry must name the Friday it prices")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"{line} ({len(line)} chars)")


if __name__ == "__main__":
    main()
