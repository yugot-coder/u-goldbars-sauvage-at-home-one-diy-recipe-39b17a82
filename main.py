#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes a single short DIY perfume recipe (an inspired-by take on the
Dior Sauvage scent, built from its public notes) to /output/entry.txt.

Standard library only. Deterministic: the same text every run.
"""

import os

RECIPE = """Sauvage at Home \u2014 inspired-by eau de toilette, 30 ml at 15%.
Top: Calabrian bergamot essential oil, 1.8 ml (36 drops).
Heart: lavender essential oil, 1.2 ml (24 drops); Sichuan pepper CO2 extract, 0.6 ml (12 drops); star anise essential oil, 0.3 ml (6 drops).
Base: ambroxan 10% dilution, 0.4 ml (8 drops); vanilla absolute 10% dilution, 0.2 ml (4 drops).
1. In a dark glass bottle, mix base first, then heart, then top \u2014 4.5 ml concentrate in all.
2. Seal and rest (macerate) the concentrate 48 hours in a cool, dark place, shaking once a day.
3. Add 25.5 ml perfumer's alcohol (96%) and swirl gently; the blend is now 15% fragrance.
4. Rest 14 days in the same cool, dark place, shaking every 2-3 days, then bottle.
Safety: patch-test one diluted drop on the inner forearm and wait 24 hours; alcohol is flammable \u2014 no flames or sparks; mix in a ventilated room; store upright, cool and dark, away from children.
"""


def main() -> None:
    outdir = os.environ.get("OUTDIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
