#!/usr/bin/env python3
"""Donut Duel entry builder (top10e)."""

import os
import sys


def recipe_lines():
    heading = "Salted Cinnamon Brown-Butter Donuts (12)"
    dough = "Dough: 500g plain flour, 7g instant yeast, 60g sugar, 5g salt, 250ml milk at 38°C/100°F, 1 egg (50g), 50g melted butter, cooled 5 min."
    glaze = "Glaze: 40g butter, 200g icing sugar, 45ml milk, 5ml vanilla, 2g cinnamon, 1g flaky salt."
    step_one = "1. Whisk milk, yeast, sugar; rest 5 min till foamy. Add flour, salt, egg, butter; knead 8-10 min to smooth, elastic, tacky not sticky."
    step_two = "2. Cover; proof 60 min at 24-27°C, doubled; poked dent springs back slowly. Roll on floured surface, 12mm thick; cut 12 rings, 8cm/3cm hole; re-roll scraps once. Cover; proof 30 min on floured tray until puffy, light."
    step_three = "3. Heat oil 5cm deep to 175°C/350°F (thermometer). Fry 3 at once, 60 sec per side, deep golden with a pale ring; return oil to 175°C between batches. Drain on rack 5 min."
    step_four = "4. Brown butter on medium heat 3-4 min, amber, nutty; cool 2 min. Whisk in sugar, milk, vanilla, cinnamon till it falls in a slow ribbon. Dip warm tops, drip excess, sprinkle flaky salt; set 10 min."
    return (heading, dough, glaze, step_one, step_two, step_three, step_four)


def assemble_recipe():
    separator = chr(10)
    return separator.join(recipe_lines())


CUE_PHRASES = (
    "floured surface",
    "floured tray",
    "thermometer",
    "medium heat",
    "poked dent springs back slowly",
    "return oil to 175°C between batches",
    "pale ring",
    "slow ribbon",
    "Salted Cinnamon",
    "flaky salt",
    "175°C",
    "proof 60 min",
    "60 sec per side",
    "Dough:",
    "Glaze:",
)


def validate_recipe(candidate):
    trimmed = candidate.strip()
    if not trimmed or candidate != trimmed:
        raise ValueError("entry is empty or padded")
    char_count = len(candidate)
    if char_count not in range(1, 1001):
        raise ValueError("entry is %d chars; gate is 1-1000" % char_count)
    byte_count = len(candidate.encode("utf-8"))
    if byte_count > 1000:
        raise ValueError("entry is %d bytes; byte gate is 1000" % byte_count)
    missing = [phrase for phrase in CUE_PHRASES if phrase not in candidate]
    if missing:
        raise ValueError("entry is missing cue %r" % missing[0])
    return candidate


def emit_recipe(payload):
    destination_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(destination_dir, exist_ok=True)
        target = os.path.join(destination_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(payload)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(payload)
    return target


def run():
    recipe = validate_recipe(assemble_recipe())
    written_to = emit_recipe(recipe)
    print("entry ready: %d chars at %s" % (len(recipe), written_to))
    return 0


if __name__ == "__main__":
    sys.exit(run())
