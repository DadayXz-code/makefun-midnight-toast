"""Midnight Honey-Chilli Toast.

Writes one original toast recipe to /output/entry.txt.
Deterministic: stdlib only, no network, no clock, no randomness.
"""

import os

RECIPE = (
    "Midnight Honey-Chilli Toast\n"
    "\n"
    "One thick slice of white bread, toasted golden at the edges "
    "and soft inside.\n"
    "\n"
    "Ingredients (4): salted butter, runny honey, chilli flakes, "
    "flaky sea salt.\n"
    "\n"
    "1. Spread the hot toast thick with cold salted butter - let it "
    "melt into every crumb.\n"
    "2. Drizzle honey in slow zigzags over the butter.\n"
    "3. Scatter a pinch of chilli flakes and a whisper of flaky "
    "salt on top.\n"
    "\n"
    "Sweet, salty, warm, with a gentle midnight kick. Eat it "
    "standing by the toaster, before the butter cools - two minutes, "
    "zero skill, pure joy.\n"
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters.
    assert 1 <= len(RECIPE) <= 600, f"recipe is {len(RECIPE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
