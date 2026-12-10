#!/usr/bin/env python3
"""One Line, One Whole Story.

Writes a single original one-line story to /output/entry.txt.

The story: a lighthouse keeper, forty years of faithful routine, one
night of forgetting, and an ending that reframes everything before it.
"""

import os

STORY = (
    "For forty years the lighthouse keeper lit the lamp every night; "
    "the one night he forgot, the ship that wrecked was bringing his "
    "son home."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(STORY)


if __name__ == "__main__":
    main()
