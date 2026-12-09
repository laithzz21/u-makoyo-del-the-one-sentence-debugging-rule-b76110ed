#!/usr/bin/env python3
"""Write the one-sentence debugging rule entry."""

import os
from pathlib import Path

ENTRY = (
    "Reproduce the bug, shrink it to the smallest failing case, log actual "
    "values instead of assumptions, and change one thing at a time—a fix "
    "you can't explain just moves it."
)


def validate(line: str) -> None:
    """Ensure the rule is one line within the 1-200 character gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("rule must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"rule must be 1-200 characters, got {len(line)}")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("rule must not contain links")
    if line != line.strip():
        raise ValueError("rule must not have leading or trailing whitespace")
    # Exactly one sentence-ending mark, at the end, so the entry cannot
    # smuggle in a second sentence past the one-sentence brief.
    terminators = [char for char in line if char in ".!?"]
    if terminators != ["."] or not line.endswith("."):
        raise ValueError("rule must be exactly one sentence ending in a period")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    expected = (ENTRY + "\n").encode("utf-8")
    entry_path.write_bytes(expected)
    # Read back and compare byte-for-byte so a truncated or altered
    # write fails loudly instead of silently shipping a bad entry.
    if entry_path.read_bytes() != expected:
        raise RuntimeError("entry.txt read-back did not match the rule")
    print(ENTRY)


if __name__ == "__main__":
    main()
