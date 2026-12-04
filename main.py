#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes a single complete omelette recipe as plain text to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).
Python 3.13 standard library only. Deterministic: the same bytes
every run. Writes nothing else, anywhere else.
"""

import os

ENTRY = """ONE-PAN OMELETTE (serves 1)

You need: 3 large eggs, 1 tbsp water, 1/4 tsp salt, pepper, 1 tbsp butter, 30 g Gruyere, 2 tbsp diced ham, 1 tbsp chives.

1. Whisk eggs, water, salt and pepper 20 seconds, until one pale gold, no foam.
2. Melt butter in a 20 cm non-stick pan over medium heat, 1 minute, until foaming.
3. Pour in eggs. Stir gently 20 seconds, then leave 30 seconds to set.
4. Scatter Gruyere and ham over half. Cook 30 seconds more, until the top is just wet.
5. Fold bare half over, slide onto a warm plate, scatter chives. Rest 30 seconds.

VARIATIONS
- Mushroom & thyme: swap ham for 3 sliced mushrooms, fried 2 minutes in butter, plus thyme.
- Smoked salmon & dill: swap Gruyere for cream cheese; top with salmon and dill after folding.

TIPS
- Cold water turns to steam and puffs the eggs; milk weighs them down.
- Pull the pan off while the top glistens -- carry-over heat finishes it golden, never rubbery.
- High heat browns before the eggs set; medium heat keeps it pale gold.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
