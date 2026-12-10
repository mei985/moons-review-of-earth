#!/usr/bin/env python3
"""Entry for the make.fun bounty 'One Line: The Moon's Review of Earth'.

Writes a single line in the voice of the Moon reviewing Earth — four
billion years of pulling the tides, and Earth's only reply is staring
back. Judged on the Moon's voice, a concrete Moon-specific observation,
wit and quotability. Deterministic, stdlib only, no input, no network,
no randomness.
"""

import os
from pathlib import Path

MAX_LEN = 140  # kit gate: /output/entry.txt must be 1-140 characters
MIN_LEN = 1

ENTRY = "Four billion years pulling your tides, and all you do is stare back at me."


def validate(line: str) -> None:
    """The entry must be exactly one line of 1-140 characters, no stray whitespace.

    The gate rejects anything that is only whitespace, so the check below
    enforces a non-empty, single-line entry within the length limit.
    """
    if not line:
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, no line breaks")
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise ValueError(f"entry must be {MIN_LEN}-{MAX_LEN} chars, got {len(line)}")


def main() -> None:
    validate(ENTRY)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"entry ({len(ENTRY)} chars): {ENTRY}")


if __name__ == "__main__":
    main()
