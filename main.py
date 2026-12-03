"""Fridge Raid Breakfast entry: writes one 10-minute, high-protein
student breakfast recipe to /output/entry.txt."""

import os

ENTRY = """Banana-Peanut Oat Pan-Cake - the 10-minute fridge-raid breakfast (1 serving, ~28g protein)

Ingredients:
- 1 ripe banana, mashed
- 2 eggs
- 40g rolled oats
- 2 tbsp peanut butter
- 3 tbsp Greek yogurt
- 1 tbsp milk
- Pinch of salt, drizzle of honey

Steps:
1. Mash the banana in a bowl, then whisk in the eggs, oats, peanut butter, yogurt, milk and salt until thick and scoopable.
2. Heat a non-stick pan on medium with a splash of oil and spread the mix into one thick round cake.
3. Cook 3-4 min until the base is golden and set, then flip and cook 2-3 min more.
4. Slide onto a plate, drizzle with honey and eat warm - one pan, no washing-up pile.

~28g protein per serving. Costs about $1.20, all from basic fridge staples."""


def main():
    # Gate self-check: 1-1000 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry is only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
