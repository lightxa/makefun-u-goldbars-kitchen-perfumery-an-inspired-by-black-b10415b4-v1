#!/usr/bin/env python3
"""Write the Midnight Roast DIY perfume recipe entry."""

import os

ENTRY = """Midnight Roast (inspired-by, not proprietary), 30g batch, 18% load:
Perfumer's alcohol 24.60g; black coffee absolute 1.40g; vanilla oleoresin 1.35g; jasmine fragrance oil 0.65g; orange blossom fragrance oil 0.55g; pear fragrance oil 0.40g; pink pepper oil 0.15g; patchouli oil 0.35g; cedarwood oil 0.55g.
Use skin-safe oils within supplier limits. In amber glass weigh patchouli, cedar, vanilla, coffee, then jasmine, orange blossom, pear, pink pepper. Add alcohol slowly, swirl clear. Pear and pepper spark first, florals form the heart, then coffee, leading by weight, cuts vanilla with dark bitterness over patchouli and cedar: deep gourmand, never a sweet cafe drink.
Seal, keep cool and dark. Macerate 14-21 days, shaking daily week one, then cure/rest 7 days. Chill 2h, paper-filter sediment if any, bottle.
Patch test: dab inner elbow, wait 24h; stop if redness/itching. Avoid eyes, broken skin, flames; keep from children."""


REQUIRED_NOTES = (
    "black coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedar",
)

REQUIRED_DETAILS = (
    "24.60g",
    "1.40g",
    "1.35g",
    "0.65g",
    "0.55g",
    "0.40g",
    "0.15g",
    "0.35g",
    "Macerate 14-21 days",
    "cure/rest 7 days",
    "Patch test",
    "wait 24h",
)


def self_check(text):
    """Guard the gate limit and every element the brief asks for."""
    assert 0 < len(text) <= 1000, len(text)
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        assert note in lowered, note
    for detail in REQUIRED_DETAILS:
        assert detail in text, detail
    assert text.count("\n") == 4, text.count("\n")


def write_entry(text):
    """Write to /output when available, else beside the caller."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")


def main():
    self_check(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
