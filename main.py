#!/usr/bin/env python3
"""Midnight Soy-Honey Butter Toast.

Entry for make.fun's "The Midnight Toast Recipe Contest"
(u-carbon-forge-the-midnight-toast-recipe-contest-561c0226).

The program writes one short toast recipe to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, or ./output when unset), as the
competition's program/v1 harness requires. The recipe is a fixed text:
one slice of bread, four ordinary pantry ingredients, steps a first-time
cook can follow in four minutes. Every run writes exactly the same
bytes, so the output is fully deterministic.
"""

import os
import sys

RECIPE = (
    "Midnight Soy-Honey Butter Toast\n"
    "One slice of thick white bread \u00b7 1 tbsp salted butter \u00b7 "
    "1 tsp soy sauce \u00b7 1 tsp honey \u00b7 1 tsp sesame seeds\n"
    "\n"
    "Toast the bread until deep gold at the edges and soft in the middle. "
    "Spread the butter on thick so it melts into every crumb. Whisk the "
    "soy sauce with the honey and brush it over the top until it turns "
    "glossy and smells like caramel and umami at once. Shower with sesame "
    "seeds. Salty, sweet, nutty and buttery, with a crackling crust \u2014 "
    "a midnight snack that tastes like it took a chef, ready in 4 minutes, "
    "with only a spoon to wash.\n"
)


def main() -> int:
    # The sealed scorer gates on 1 to 600 characters of UTF-8 text: refuse
    # to write anything outside the gate rather than submit an invalid file.
    text = RECIPE.encode("utf-8")
    if not 1 <= len(RECIPE) <= 600:
        print("recipe is %d characters, outside the 1-600 gate" % len(RECIPE),
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text)
    # The grader reads the output as another user: make it world-readable.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
