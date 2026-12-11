"""Write the one-line recipe entry for this Make.fun bounty.

The dish uses exactly three ingredients. Salted butter carries the
seasoning, so nothing extra sneaks in as a fourth ingredient; the
elevation is technique alone — browning the butter and leaving the
gnocchi untouched in the pan long enough to crisp.
"""

import os
import sys
from pathlib import Path

LINE = (
    "500g potato gnocchi, 60g salted butter, 12 sage leaves: brown "
    "butter till nutty, fry untouched 3 min a side, toss; "
    "shattering gold edges, pillowy middles."
)

# The three ingredients the line must name, nothing more.
INGREDIENTS = ("potato gnocchi", "salted butter", "sage")

# Tempting additions that would quietly become a fourth ingredient.
FORBIDDEN = ("lemon", "oil", "parmesan", "garlic", "flaky salt", "pepper")


def check(line: str) -> None:
    """Refuse to write anything the gate or the brief would reject."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} characters, limit is 160")
    lowered = line.lower()
    for name in INGREDIENTS:
        if name not in lowered:
            raise ValueError(f"entry does not name ingredient: {name}")
    for name in FORBIDDEN:
        if name in lowered:
            raise ValueError(f"entry sneaks in a fourth ingredient: {name}")


def main() -> int:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
