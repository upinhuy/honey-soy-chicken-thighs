#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (at most 160 characters) to /output/entry.txt:
a 3-ingredient home recipe that tastes expensive.
"""

import os

RECIPE = (
    "Chicken thighs, honey, soy sauce: sear skin-down till the skin "
    "crackles, glaze with honey and soy, rest 5 minutes — lacquered, "
    "sticky, like a $40 bistro plate."
)


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert "\n" not in text, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
