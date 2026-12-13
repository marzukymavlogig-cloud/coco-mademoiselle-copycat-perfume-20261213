#!/usr/bin/env python3
"""Write the entry text: a beginner DIY perfume recipe (<=800 chars)."""
import os

RECIPE = """Orange Veil, Rose Heart — a 10 ml inspired-by perfume

You need: a 10 ml spray bottle, funnel, 8 ml perfumer's alcohol (or 190-proof vodka), and the oils below. Add drops in this order, swirling after each layer:

Base: patchouli 3, vetiver 1, vanilla 3, white musk fragrance oil 2.
Heart: May rose (rose absolute/oil) 4, jasmine 3, lychee fragrance oil 3.
Top: Sicilian/sweet orange 5, bergamot (FCF, sun-safe) 6.

Top up with alcohol, cap, shake 20 seconds. Rest 3 days in a dark cupboard, shaking daily; rounder by day 7. Patch-test your inner elbow first. Spray wrists and neck; don't rub.

The idea: build backwards, base first, so citrus lands as a veil over rose and patchouli instead of vanishing — bright orange, rosy lychee heart, warm musky dry-down. Flammable; keep from eyes/children.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
