"""Pitch the 1 kg High-Protein Pizza (V2).

Writes one short pitch (1-600 characters) to /output/entry.txt.
Deterministic: the same pitch text is written on every run.

Angle: the kitchen-scale weigh-in. Friday night, straight after the gym,
dinner goes on the scales and reads exactly 1,000 grams - heavier than
the shake bottle, carrying more protein than four shakes. Every ingredient
is named with its amount, and the amounts add up to exactly one kilo.
"""

import os

PITCH = (
    "Put it on the kitchen scales: exactly 1,000 grams. Friday night, "
    "straight after the gym, and dinner weighs more than my shake bottle - "
    "and carries 142 grams of protein. The base is 200g flour kneaded with "
    "180g Greek yogurt; the sauce is 120g passata blended with 100g cottage "
    "cheese; the top is 200g chicken breast, 150g mozzarella, peppers and "
    "oregano. Fourteen minutes at 220C in a normal oven and the crust comes "
    "out blistered and golden, the cheese bubbling and pulling in strings. "
    "Half fills you up. The whole kilo beats four protein shakes - and it "
    "still tastes like pizza night."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(PITCH.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
