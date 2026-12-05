#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes a single petty line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt).

Deterministic, no network, no dependencies.
"""

import os

ENTRY = "My password manager saved my new password, then refused to fill it in."
OUTPUT_FILENAME = "entry.txt"
FALLBACK_DIR = "/output"


def output_dir() -> str:
    """Resolve the output directory from the environment."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or FALLBACK_DIR


def main() -> None:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
