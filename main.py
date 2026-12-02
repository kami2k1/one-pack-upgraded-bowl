#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes the complete upgraded instant-noodle recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic, no network, no clock, no randomness.
"""

import os

RECIPE = """Miso-Sesame Upgrade

Broth: 500ml water, 1 tbsp miso, 1 tsp each sesame oil and soy sauce, 1/2 tsp sugar, 1 tsp rice vinegar, 1 garlic clove, 1cm ginger, grated, pinch chilli.
Protein: 80g pork belly, thin-sliced.
Vegetables: 60g mushrooms, 1 spring onion, 40g baby spinach.
Egg: 1 large egg; toppings: 1 tsp sesame seeds, 1/2 tsp chilli oil.

1. Boil water on high; add miso, soy, sugar, vinegar, garlic, ginger, chilli; simmer 2 min on medium.
2. Add pork and mushrooms; cook 2 min, medium-high.
3. Add noodles and sachet; cook 3 min, stirring. Add spinach for the last 30 sec.
4. Meanwhile soft-boil the egg 6.5 min; peel, halve.
5. Serve; top with egg, spring onion, sesame, chilli oil.

Variations: (1) Prawn: 100g prawns for pork, lime for vinegar. (2) Veggie: 100g tofu, 1 tbsp peanut butter in broth.

Tips: (1) Cook noodles in the boosted broth, not water, so they soak it up. (2) The 6.5-min egg's jammy yolk enriches the broth. (3) Serve at once: noodles drink broth and go soggy fast.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
