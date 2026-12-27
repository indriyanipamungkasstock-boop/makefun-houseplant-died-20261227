#!/usr/bin/env python3
"""My Houseplant Died, One Sentence: Its Funniest Excuse — make.fun entry.

Writes one original one-sentence excuse from a dead houseplant to
/output/entry.txt.

The joke: the plant endured nine days alone on nothing but shower
steam and spite, and when the owner's cat ate its last good leaf
right in front of it, the plant chose death as the classier option
rather than live on as a chewed-up embarrassment. Petty, wounded,
absurdly dignified — a plant that quits with its pride intact.
"""

import os

ENTRY = (
    "I held out for nine days on shower steam and spite, then your cat "
    "ate my last good leaf in front of me, and I decided dying was the "
    "classier option."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
