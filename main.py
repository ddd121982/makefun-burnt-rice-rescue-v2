"""Save the Burnt Rice: A Three-Step Kitchen Rescue - make.fun entry.

Variants considered (lessons check: 3 candidates, exact
number/time evidence, ending on action or dialogue, title
carries the hook):
1. bread slice absorbs smell
2. dont stir lift top, damp towel 5min, lemon (picked: texture + smell, exact times)
3. rinse it (rejected: mushy)

Gate: 1 to 280 characters in /output/entry.txt.
"""

import os

# Revised after first draft (lessons check): exact
# number/time evidence kept, ending lands on action.
ENTRY = "1. Off the heat now; don't stir - lift only the pale top rice into a clean bowl, leaving dark grains behind. 2. Cover 5 minutes with a damp towel under the lid; trapped steam softens it. 3. Fluff with 1 tsp butter or lemon; smell fades, grains stay separate."


def validate(text):
    assert 1 <= len(text) <= 280, len(text)
    assert text.strip() == text


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
