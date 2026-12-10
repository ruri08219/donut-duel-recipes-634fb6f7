#!/usr/bin/env python3
"""Donut Duel entry generator.

Writes the chosen recipe — Brown-Butter Vanilla-Glazed Donuts
(makes 12) — to /output/entry.txt as UTF-8 text.

The recipe is assembled from named parts: a title line, an
ingredients paragraph, and five numbered method steps. Each part
is a plain string constant; the assembly joins them with newlines.
"""

import os

TITLE = "Brown-Butter Vanilla-Glazed Donuts (makes 12)"

DOUGH = (
    "Dough: 375 g plain flour, 7 g instant yeast, 50 g caster sugar, "
    "5 g salt, 180 ml warm whole milk (40 C), 1 large egg, "
    "40 g soft butter."
)

FRYING = "Frying: 1 L neutral oil."

GLAZE = (
    "Glaze: 60 g brown butter, 150 g icing sugar, 45 ml milk, "
    "1 tsp vanilla extract, pinch of salt."
)

INGREDIENTS = DOUGH + " " + FRYING + " " + GLAZE

STEPS = [
    "1. Whisk flour, yeast, sugar, salt. Add milk and egg; knead 8 min "
    "until smooth. Knead in butter, 2 min more.",
    "2. Cover; rise 60 min somewhere warm until doubled.",
    "3. Roll 1 cm thick. Cut 12 rings (8 cm cutter, 3 cm hole). "
    "Rest 30 min until puffy.",
    "4. Heat oil to 175 C. Fry 60-75 sec per side until deep golden. "
    "Drain on a rack 5 min.",
    "5. Whisk glaze until smooth. Dip each donut once; set 10 min. "
    "The first bite crackles, then melts - and the last crumb is gone "
    "before the glaze has set.",
]

OUTPUT_PATH = "/output/entry.txt"

# Gate from the competition rules: entry text must be 1-1000 characters.
MAX_CHARS = 1000


def build_recipe() -> str:
    """Assemble the chosen recipe from its named parts."""
    parts = [TITLE, INGREDIENTS] + STEPS
    return "\n".join(parts) + "\n"


def main() -> None:
    text = build_recipe()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "recipe length %d outside the 1-%d character gate" % (len(text), MAX_CHARS)
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
