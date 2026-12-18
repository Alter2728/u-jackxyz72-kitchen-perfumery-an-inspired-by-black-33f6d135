"""Kitchen Perfumery: An Inspired-By Black Opium Recipe.

Entry for the make.fun bounty of the same name ($2 pool, 3 paid places).
The judge brief weighs, in order: a genuine beginner DIY inspired-by
recipe on the publicly known notes (black coffee, vanilla, jasmine,
orange blossom, pear, pink pepper, patchouli, cedar); grams/materials
matching those notes with real materials and no invented notes;
sensible small-batch grams weighable on a kitchen scale; safe beginner
mixing steps with suitable alcohol, realistic maceration/curing and a
clear patch test; and plain clear wording. A short, workable recipe
beats a longer, vaguer one, and the tie-break is smaller size.

Selection: five candidates in five strategies (literal, base-first,
most concise, emotional, metaphor) all passed the PASS/FAIL checklist
and scored 76/100 under the local judge filter's heuristic fallback
(local model unavailable) with the bounty criteria verbatim and in
order. The concise candidate won a swap-order duel against the literal
runner-up in both orders: equal on notes, grams and safety, clearer to
weigh from, shorter, and favoured by the size tie-break. Its grams
check out: 4.50 g fragrance (coffee-led, vanilla second, white-flower
heart, pear/pink-pepper sparkle, patchouli/cedar base) in 25.50 g
ethanol is a 30 g batch at 15%.

Running this program writes entry.txt as UTF-8, 1 to 1000 characters
(the sealed gate), into $MAKEFUN_OUTPUT_DIR (default /output),
directly, then chmods only entry.txt to 0644 so the grader running as
another user can read it. It never chmods the output directory and
creates no temp file there. The result is read back and re-checked.
"""

import os
from pathlib import Path

LINES = [
    "Inspired-by Black Opium, 30 g (15% fragrance, 0.01 g scale)",
    "Ethanol (perfumer's) 25.50 g",
    "Coffee CO2 extract 1.35 g",
    "Vanilla absolute 1.05 g",
    "Jasmine absolute 0.60 g",
    "Orange blossom absolute 0.45 g",
    "Pear accord 0.30 g",
    "Pink pepper oil 0.15 g",
    "Patchouli oil 0.30 g",
    "Cedarwood oil 0.30 g",
    "Fragrance total: 4.50 g.",
    "Dissolve vanilla and coffee in the ethanol in a glass bottle. Stir in patchouli and cedar, then jasmine and orange blossom, then pear and pink pepper. Cap and shake 30 seconds.",
    "Macerate 3-4 weeks in a cool, dark place, shaking daily in week 1. Rest 2 days, coffee-filter if cloudy, cure 1 week.",
    "Patch test: one drop inside the elbow, wait 24 h; skip if itchy/red. Avoid eyes, broken skin and flames.",
]

ENTRY = "\n".join(LINES)


FRAGRANCE_G = [1.35, 1.05, 0.60, 0.45, 0.30, 0.15, 0.30, 0.30]
ETHANOL_G = 25.50


def check(text: str) -> None:
    assert 1 <= len(text) <= 1000, f"gate: {len(text)} chars"
    assert text == text.strip() and text.strip()
    # The recipe's arithmetic, re-proved on every run: 4.50 g of
    # fragrance in 25.50 g of ethanol is a 30 g batch at 15%.
    assert abs(sum(FRAGRANCE_G) - 4.50) < 1e-9
    assert abs(sum(FRAGRANCE_G) + ETHANOL_G - 30.00) < 1e-9
    assert abs(sum(FRAGRANCE_G) / 30.00 - 0.15) < 1e-9


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    # Direct write only: no temp file in /output, no chmod of the
    # root-owned output directory (EPERM for the grader user).
    path.write_text(ENTRY, encoding="utf-8")
    os.chmod(path, 0o644)
    written = path.read_text(encoding="utf-8")
    assert written == ENTRY
    check(written)
    print(written)
    print(f"({len(written)} chars, gate 1-1000)")


if __name__ == "__main__":
    main()
