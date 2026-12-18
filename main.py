#!/usr/bin/env python3
"""Write a beginner inspired-by perfume recipe to /output/entry.txt.

The recipe is an original kitchen-perfumery interpretation of the public
note list (black coffee, vanilla, jasmine, orange blossom, pear, pink
pepper, patchouli, cedar); it does not claim to copy any branded formula.
Set OUTPUT_DIR to override the output directory for local testing.
"""

import os
from pathlib import Path

ENTRY = """Midnight Coffee Vanilla: inspired by Black Opium's public notes, not a copy.
Beginner batch: 30g (about 33ml), 16.7% fragrance. Use cosmetic-grade fragrance oils/absolutes; obey any lower supplier IFRA/skin limit.
Weigh vanilla 1.40g + black coffee 1.20g (sweet, dark soul); jasmine 0.70g + orange blossom 0.60g (white-floral heart); pear 0.45g + pink pepper 0.15g (bright, spicy top); patchouli 0.30g + cedar 0.20g (woody base). Fragrance = 5.00g. Add perfumer's alcohol (95% ethanol) 25.00g; total 30.00g.
Method: In glass, swirl patchouli, cedar, vanilla, coffee; add jasmine, orange blossom, then pear, pink pepper. Cap, rest 48 hours. Add alcohol in two parts, shaking. Macerate 3-4 weeks cool and dark, shaking daily in week 1; filter into a spray bottle if cloudy.
Safety: Patch-test one spray inside the elbow; wait 24-48 hours, stop if red/itchy. Avoid eyes, broken skin, children and flames (flammable); do not ingest. If pregnant/sensitive, ask a professional. Label ingredients/date.
"""

# Fragrance components in grams, in the order named in the entry.
COMPONENTS_G = {
    "vanilla": 1.40,
    "black coffee": 1.20,
    "jasmine": 0.70,
    "orange blossom": 0.60,
    "pear": 0.45,
    "pink pepper": 0.15,
    "patchouli": 0.30,
    "cedar": 0.20,
}
ALCOHOL_G = 25.00
TOTAL_G = 30.00


def validate(entry: str) -> None:
    """Fail loudly if the entry ever drifts from the competition limits."""
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(entry)}")
    fragrance = round(sum(COMPONENTS_G.values()), 2)
    if fragrance != 5.00 or round(fragrance + ALCOHOL_G, 2) != TOTAL_G:
        raise ValueError("component grams no longer sum to the batch total")
    for note in COMPONENTS_G:
        if note not in entry:
            raise ValueError(f"missing note: {note}")
    for required in ("Macerate 3-4 weeks", "Patch-test", "24-48 hours", "flammable"):
        if required not in entry:
            raise ValueError(f"missing required guidance: {required}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
