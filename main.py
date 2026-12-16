#!/usr/bin/env python3
"""Kitchen Candle: inspired-by Mahogany Teakwood recipe.

Built only from the public notes -- rich mahogany, black
teakwood, dark oak, frosted lavender -- as an original
inspired-by blend, never the proprietary formula. The
amounts are for one 200 g soy candle a first-timer can
pour: wax and fragrance weighed in grams so the load adds
up, a wick size named, melt and pour temperatures given,
a real curing time, and one burn-safety note. The whole
recipe stays inside the 1000-character cap.
"""

import os

# Revision: wax plus fragrance rechecked to total 200 g
# at a 9% load a first-timer can weigh without a chart.
RECIPE = """Inspired-by Mahogany Teakwood candle, 200 g (original blend, public notes only)
- Soy wax flakes: 182 g
- Fragrance oil, mahogany/teakwood type: 18 g (9% load)
- Wick: cotton-core, size for a 75 mm jar (e.g. CD 14)
- Jar: 75 mm diameter, heatproof
Blend the fragrance from public notes: rich mahogany and black teakwood first, dark oak under them, a little frosted lavender on top to keep it cool, not sweet.
1. Fix the wick centred in the jar.
2. Melt wax to 75 C, take off heat.
3. At 60 C stir in fragrance 2 minutes.
4. Pour slowly at 55 C, leave 24 hours untouched.
5. Trim wick to 5 mm; cure 7 days before first burn.
Safety: never leave a burning candle unattended, and stop burning when 10 mm of wax remains."""


def main():
    assert len(RECIPE) <= 1000, len(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
