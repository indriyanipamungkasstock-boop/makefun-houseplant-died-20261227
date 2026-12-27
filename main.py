#!/usr/bin/env python3
"""Dead-houseplant excuse entry.

Writes one sentence to /output/entry.txt: the funniest excuse a
houseplant could give for dying. Exactly 148 characters, inside
the 1-200 character limit.

The joke: the plant frames its death as a choice, not a failure.
It survived nine days on nothing but shower steam and spite --
a stubborn, low-effort survival strategy -- and then the cat ate
its last good leaf right in front of it. Rather than endure that
final indignity, the plant decided that dying was the classier
option. Dignity, even in death, beats being a chewed-up prop.
"""

from pathlib import Path

ENTRY = (
    "I held out for nine days on shower steam and spite, then your cat "
    "ate my last good leaf in front of me, and I decided dying was the "
    "classier option."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> None:
    """Write the excuse sentence to the given path."""
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
