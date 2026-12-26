"""Midnight Roast: an original inspired-by DIY perfume recipe.

Formula logic: a 30g batch at 18% fragrance load (5.40g aromatics in
24.60g perfumer's alcohol). Black coffee (1.40g) deliberately outweighs
vanilla (1.35g) so dark bitterness leads and vanilla only rounds it,
keeping the blend a deep gourmand rather than a sweet cafe drink.
Jasmine and orange blossom (0.65g, 0.55g) form a restrained floral
heart, pear (0.40g) and pink pepper (0.15g) give a brief sparkling top,
and patchouli (0.35g) with cedarwood (0.55g) ground the drydown without
swamping the coffee-vanilla core. Inspired only by the publicly known
notes; this is not any proprietary formula.
"""

from pathlib import Path

ENTRY = """Midnight Roast (inspired-by, not proprietary), 30g batch, 18% load:
Perfumer's alcohol 24.60g; black coffee absolute 1.40g; vanilla oleoresin 1.35g; jasmine fragrance oil 0.65g; orange blossom fragrance oil 0.55g; pear fragrance oil 0.40g; pink pepper oil 0.15g; patchouli oil 0.35g; cedarwood oil 0.55g.
Use skin-safe oils within supplier limits. In amber glass weigh patchouli, cedar, vanilla, coffee, then jasmine, orange blossom, pear, pink pepper. Add alcohol slowly, swirl clear. Pear and pepper spark first, florals form the heart, then coffee, leading by weight, cuts vanilla with dark bitterness over patchouli and cedar: deep gourmand, never a sweet cafe drink.
Seal, keep cool and dark. Macerate 14-21 days, shaking daily week one, then cure/rest 7 days. Chill 2h, paper-filter sediment if any, bottle.
Patch test: dab inner elbow, wait 24h; stop if redness/itching. Avoid eyes, broken skin, flames; keep from children."""


def self_check() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    lowered = ENTRY.lower()
    for note in (
        "black coffee", "vanilla", "jasmine", "orange blossom",
        "pear", "pink pepper", "patchouli", "cedar",
    ):
        assert note in lowered, note
    assert ENTRY.count("g;") + ENTRY.count("g.") >= 9  # grams per ingredient
    assert "macerate" in lowered
    assert "cure" in lowered
    assert "patch test" in lowered


def main() -> None:
    self_check()
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
