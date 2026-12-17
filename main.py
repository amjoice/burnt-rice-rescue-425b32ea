"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps to /output/entry.txt, rescuing the
edible top layer of a pot of freshly cooked rice whose bottom has
scorched: vent the burnt steam without stirring, lift only the pale
top layer leaving a buffer above the char, then let white bread drink
the smoke before fork-fluffing so the grains stay separate and fluffy.
"""

import os

STEPS = (
    "1. Off the heat, lid ajar to vent burnt steam; don't stir or scrape.\n"
    "2. Spoon only pale top rice into a clean bowl, leaving a "
    "finger-thick buffer above the char.\n"
    "3. Lay white bread on top, cover 10 minutes to drink the smoke, "
    "then fork-fluff: separate, fluffy, char-free."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(STEPS)


if __name__ == "__main__":
    main()
