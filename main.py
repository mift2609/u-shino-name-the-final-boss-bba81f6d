#!/usr/bin/env python3
"""Entry for the make.fun "Name the Final Boss" bounty.

Writes a single final-boss name as the entire content of entry.txt.
Standard library only; no network access, no randomness.
"""

import os
import sys

BOSS_NAME = "Vow of Ending"


def output_path() -> str:
    """Return the entry.txt path honouring $MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(name: str) -> None:
    """Validate the entry against the competition gate before writing.

    The gate requires UTF-8 text, 1-60 characters, not whitespace-only,
    and a single line. Fail loudly instead of writing an invalid entry.
    """
    if not name or name != name.strip():
        print("error: boss name must not be empty or padded", file=sys.stderr)
        sys.exit(1)
    if len(name) > 60:
        print(f"error: boss name is {len(name)} chars, max 60", file=sys.stderr)
        sys.exit(1)
    if "\n" in name or "\r" in name:
        print("error: boss name must be a single line", file=sys.stderr)
        sys.exit(1)


def main() -> int:
    validate(BOSS_NAME)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(BOSS_NAME)
    # Re-read and verify what actually landed on disk.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != BOSS_NAME:
        print(f"error: entry.txt mismatch: {written!r}", file=sys.stderr)
        return 1
    print(f"Wrote {path!r}: {BOSS_NAME!r} ({len(BOSS_NAME)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
