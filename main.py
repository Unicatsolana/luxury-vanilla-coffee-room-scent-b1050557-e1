#!/usr/bin/env python3
"""Write the vanilla-coffee room scent recipe to entry.txt."""

import sys
from pathlib import Path

ENTRY = """Toasted Vanilla-Coffee Simmer Pot
750 ml water; 25 g whole coffee beans, cracked once (not ground); 2 tsp vanilla extract; 1 cinnamon stick; 4 crushed cardamom pods; 2 orange-peel strips (no pith); 1 tsp cocoa; 1 tsp dark brown sugar; pinch of salt.
1. Toast beans, cinnamon and cardamom dry in a pot, medium heat, 60-90 sec, shaking, until nutty; no smoke.
2. Add water, peel, cocoa, sugar, salt. Bare simmer, lowest heat, lid ajar, 25 min. Boiling turns coffee harsh.
3. Off heat, stir in vanilla; rest 5 min so it does not cook away. Back on lowest heat, uncovered.
Top up 200 ml hot water every 45 min; lasts 3-4 hours. Discard after. Room scent only; never leave unattended.
Scent: vanilla-caramel first, mellow roast coffee below, orange-cardamom lift, soft cocoa finish."""


def validate_entry(entry: str) -> None:
    if not 1 <= len(entry) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(entry)}")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    for char in entry:
        if char != "\n" and (ord(char) < 32 or ord(char) == 127):
            raise ValueError(f"entry contains control character U+{ord(char):04X}")
    for step in ("1.", "2.", "3."):
        if step not in entry:
            raise ValueError(f"entry is missing numbered step {step}")
    if "room scent only" not in entry.lower():
        raise ValueError("entry is missing the 'room scent only' safety phrase")


def main() -> None:
    validate_entry(ENTRY)

    output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
