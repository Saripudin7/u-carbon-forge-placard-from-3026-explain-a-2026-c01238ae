#!/usr/bin/env python3
"""Placard from 3026: one deadpan museum wall card for a 2026 household object.

Writes a single sentence to /output/entry.txt (or $MAKEFUN_OUTPUT/entry.txt).
Python standard library only. Deterministic: the same fixed text every run.
"""

import os
import sys

ENTRY = (
    "Television remote control, 2026: a hand-held slab of fifty-two buttons, "
    "of which its owners used four, wrapped in cling film to protect it from "
    "the very hands it was made for."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate(text: str) -> None:
    """Gate checks mirroring the competition scorer (RULES.txt)."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be only whitespace")
    if not (MIN_CHARS <= len(stripped) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(stripped)}"
        )
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: one terminating full stop, at the end.
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Re-check the exact bytes on disk, as the sealed scorer will see them:
    # the trailing newline counts toward the 1-280 character gate.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if not (MIN_CHARS <= len(written) <= MAX_CHARS):
        raise ValueError(
            f"written file must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(written)}"
        )
    if written.rstrip("\n") != ENTRY:
        raise ValueError("written file does not match the validated entry")
    return 0


if __name__ == "__main__":
    sys.exit(main())
