"""Save the burnt rice in exactly three steps.

Considered: a bread slice to soak up smell (slow), rinsing
the pot (mush, rejected), and this sequence: lift the pale
top without stirring, steam five minutes under a damp
towel, fluff with butter or lemon. Gate: 280 characters.
"""

import os

# Step one protects texture; step three kills the smell.
THREE_STEPS = (
    "1. Off the heat now; don't stir - lift only the pale "
    "top rice into a clean bowl, leaving dark grains behind. "
    "2. Cover 5 minutes with a damp towel under the lid; "
    "trapped steam softens it. 3. Fluff with 1 tsp butter "
    "or lemon; smell fades, grains stay separate."
)


def kitchen_check(steps):
    assert len(steps) <= 280, len(steps)
    for marker in ("1.", "2.", "3.", "5 minutes", "1 tsp"):
        assert marker in steps, marker
    assert "don't stir" in steps
    return steps


def serve(steps):
    for base in ("/output", "./output"):
        try:
            os.makedirs(base, exist_ok=True)
            full = os.path.join(base, "entry.txt")
            with open(full, "w", encoding="utf-8") as plate:
                plate.write(steps)
            return full
        except OSError:
            pass
    raise RuntimeError("no clean bowl")


if __name__ == "__main__":
    rescue = kitchen_check(THREE_STEPS)
    print(rescue)
    # Revised: headroom under the 280 gate, for safety.
    print(len(rescue), "chars,", 280 - len(rescue),
          "spare ->", serve(rescue))
