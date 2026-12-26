"""Steam-Melt Lacy Edges — a one-line cheeseburger recipe.

The whole entry is a single line of 153 characters, inside the
160-character cap, written to /output/entry.txt for the harness.
Smashing the beef paper-thin gives crisp, lacy edges; covering
the cheese so it melts in trapped steam keeps the centre molten
instead of drying out on the griddle. A bun toasted in beef fat,
plus pickles, onion and the ketchup-mustard pair, finishes the
classic fast-food build the line describes.
"""

import os

RECIPE = (
    "Smash 50g beef paper-thin till lacy-edged, salt, flip once, "
    "melt American cheese in steam, stack on fat-toasted bun with "
    "pickles, onion, ketchup-mustard."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
