#!/usr/bin/env python3
"""Write the One Pound, One Perfect Banana Cake recipe to /output/entry.txt."""

import os

RECIPE = """One Pound, One Perfect Banana Cake
Need: 1 lb (454 g) flour, 1 lb (454 g) soft butter, 1 lb (454 g) sugar, 1 lb (454 g) eggs (~8 shelled), 1 lb (454 g) very ripe bananas, peeled (black-speckled). Plus 2 tsp baking powder, 1 tsp salt, 2 tsp vanilla.
Heat oven 175°C/350°F. Grease/line a 9x5-inch loaf pan.
Cream butter+sugar 3 min until pale/fluffy. Beat eggs in one by one. Mash bananas; stir in with vanilla. Fold in flour, baking powder, salt until no streaks. Level in pan.
Bake 60-70 min until golden, risen, edges pull away, top springs back, skewer clean/moist crumbs. Cool 15 min in pan, then rack.
Variations: 1) Choc-walnut: add 100 g choc chips + 75 g toasted walnuts. 2) Spiced rum-raisin: add 2 tsp cinnamon, 1 tsp ginger, 100 g rum-soaked raisins.
Fail-proof tips: Moist crumb — don't overbake; remove at first clean skewer, extra time dries it. Even rise — room-temp butter/eggs trap air; cold split/sink. Banana flavour — use black fragrant bananas; pale fruit is bland."""


def main() -> None:
    text = RECIPE
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"Recipe length {len(text)} is outside 1-1000 characters")
    if not text.strip():
        raise ValueError("Recipe must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(len(text))


if __name__ == "__main__":
    main()
