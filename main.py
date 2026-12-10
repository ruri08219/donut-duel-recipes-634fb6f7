"""Donut Duel: Recipes Go Head to Head — entry program.

Writes the chosen donut recipe (Brown-Butter Vanilla-Glazed Donuts) to
/output/entry.txt, the single text the house judge compares.
"""

import os

RECIPE = """Brown-Butter Vanilla-Glazed Donuts (makes 12)
Dough: 375 g plain flour, 7 g instant yeast, 50 g caster sugar, 5 g salt, 180 ml warm whole milk (40 C), 1 large egg, 40 g soft butter. Frying: 1 L neutral oil. Glaze: 60 g brown butter, 150 g icing sugar, 45 ml milk, 1 tsp vanilla extract, pinch of salt.
1. Whisk flour, yeast, sugar, salt. Add milk and egg; knead 8 min until smooth. Knead in butter, 2 min more.
2. Cover; rise 60 min somewhere warm until doubled.
3. Roll 1 cm thick. Cut 12 rings (8 cm cutter, 3 cm hole). Rest 30 min until puffy.
4. Heat oil to 175 C. Fry 60-75 sec per side until deep golden. Drain on a rack 5 min.
5. Whisk glaze until smooth. Dip each donut once; set 10 min. The first bite crackles, then melts - and the last crumb is gone before the glaze has set.
"""


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
