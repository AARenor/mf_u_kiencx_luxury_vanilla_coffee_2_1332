"""Write one short vanilla-coffee room scent recipe for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Guests at seven. On the stove: 250 ml water, 1 tsp instant coffee, 1 tbsp sugar, half a vanilla pod, low for ten minutes. By dessert the hallway smells like a bakery an hour after it closed."


def output_directory() -> Path:
    """MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output."""
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        name = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        name = os.environ["OUTPUT_DIR"]
    else:
        name = "/output"
    return Path(name)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
