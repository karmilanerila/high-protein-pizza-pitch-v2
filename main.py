"""Pitch the 1 kg High-Protein Pizza (V2).

Writes one short pitch to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Angle: Friday-night meal-prep story — taste first, protein math as the
payoff, one bake that feeds the whole week. Stdlib only.
"""

import os


def build_pitch():
    lines = [
        "Friday night, no delivery app, no guilt.",
        "You pull a whole kilo of pizza out of your own oven, crust",
        "blistered at the edges, mozzarella bubbling, pepperoni",
        "crisping, tomato sauce smoky and rich, and every slice",
        "still works as hard as your gym session. The dough itself",
        "does the heavy lifting: 300 g flour folded with 250 g",
        "Greek yoghurt, then 200 g chicken breast, 150 g mozzarella",
        "and a handful of spinach on top. One bake, one supermarket",
        "shop, four lunches boxed for the week, about 130 g of",
        "protein in the whole pie. It tastes like a cheat meal.",
        "It eats like a meal plan. Bake it tonight.",
    ]
    pitch = " ".join(lines)
    return " ".join(pitch.split())


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    pitch = build_pitch()
    assert 1 <= len(pitch) <= 600, f"pitch length {len(pitch)} out of range"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(pitch.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
