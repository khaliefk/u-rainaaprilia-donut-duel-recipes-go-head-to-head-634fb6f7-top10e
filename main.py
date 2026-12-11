#!/usr/bin/env python3
"""Entry for Donut Duel: Recipes Go Head to Head (top10e resubmit candidate)."""

import os
import sys

ENTRY = "\n".join(
    [
        "Salted Cinnamon Brown-Butter Donuts (12)",
        "Dough: 500g plain flour, 7g instant yeast, 60g sugar, 5g salt, 250ml milk at 38°C/100°F, 1 egg (50g), 50g melted butter, cooled 5 min.",
        "Glaze: 40g butter, 200g icing sugar, 45ml milk, 5ml vanilla, 2g cinnamon, 1g flaky salt.",
        "1. Whisk milk, yeast, sugar; rest 5 min till foamy. Add flour, salt, egg, butter; knead 8-10 min to smooth, elastic, tacky not sticky.",
        "2. Cover; proof 60 min at 24-27°C, doubled; poked dent springs back slowly. Roll on floured surface, 12mm thick; cut 12 rings, 8cm/3cm hole; re-roll scraps once. Cover; proof 30 min on floured tray until puffy, light.",
        "3. Heat oil 5cm deep to 175°C/350°F (thermometer). Fry 3 at once, 60 sec per side, deep golden with a pale ring; return oil to 175°C between batches. Drain on rack 5 min.",
        "4. Brown butter on medium heat 3-4 min, amber, nutty; cool 2 min. Whisk in sugar, milk, vanilla, cinnamon till it falls in a slow ribbon. Dip warm tops, drip excess, sprinkle flaky salt; set 10 min.",
    ]
)

REQUIRED_CUES = [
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
]


def check(text):
    if text != text.strip() or not text.strip():
        raise ValueError("entry is empty or padded")
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry is %d chars; gate is 1-1000" % len(text))
    if len(text.encode("utf-8")) > 1000:
        raise ValueError("entry is %d bytes; byte gate is 1000" % len(text.encode("utf-8")))
    for cue in REQUIRED_CUES:
        if cue not in text:
            raise ValueError("entry is missing cue %r" % cue)
    text.encode("utf-8")
    return text


def main():
    text = check(ENTRY)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print("entry ready: %d chars at %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
