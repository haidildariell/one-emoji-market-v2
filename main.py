"""One Emoji for the Market Today -- v2 entry builder.

Writes exactly one emoji to entry.txt: the champion pick for the market
on 6 Dec 2026. Bitcoin fell ~27% in a week and nobody found the ripcord.

Stdlib only. Writes one file and reads nothing else.
The output file holds the single emoji and nothing else -- no trailing
newline, so the entry is exactly one emoji character.
"""

import os

CHAMPION = "\U0001FA82"  # parachute: BTC dove before anyone found the ripcord

RATIONALE = "Bitcoin fell ~27% in a week and nobody found the ripcord."


def champion():
    """Return the single emoji that reads the market today."""
    return CHAMPION


def describe():
    """Return the one-line read behind the champion pick."""
    return RATIONALE


def output_path():
    """Resolve where entry.txt goes (MAKEFUN_OUTPUT_DIR overrides /output)."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main():
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(champion())


if __name__ == "__main__":
    main()
