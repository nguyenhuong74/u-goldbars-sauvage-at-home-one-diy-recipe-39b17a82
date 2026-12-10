#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes a single original DIY recipe that recreates the Dior Sauvage
scent at home from its public notes, to /output/entry.txt.

Standard library only. No network, no randomness, no files read:
the recipe text is embedded below, so every run writes identical bytes.
"""

import os

RECIPE = """SAUVAGE AT HOME - DIY INSPIRED-BY EAU DE TOILETTE (30 ml, 15%)

CONCENTRATE - add to an amber glass bottle, base first, then heart, then top:
Base: ambroxan 10% dilution, 15 drops (0.75 ml); vanilla absolute 10%, 12 drops (0.6 ml).
Heart: Sichuan pepper extract, 10 drops (0.5 ml); lavender oil, 20 drops (1.0 ml); star anise oil, 6 drops (0.3 ml).
Top: Calabrian bergamot oil, 30 drops (1.5 ml).

MACERATE & DILUTE: Top up with perfumer's alcohol (95%) to 30 ml. Seal, shake, and rest 14 days in a cool, dark place, shaking daily. Chill 24 h, then filter through a coffee filter if cloudy. Final strength: ~15% eau de toilette.

SAFETY: Patch-test one diluted drop on your inner arm and wait 24 h before wearing. Alcohol is flammable - no flames or heat nearby. Mix with windows open. Store the amber bottle cool, dark and upright, away from children; use within 6 months. Bergamot is phototoxic: avoid sun on sprayed skin for 12 h.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
