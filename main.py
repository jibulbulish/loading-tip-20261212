#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one loading-screen tip: never sit on the bed dressed to go out.

The mattress is undefeated, so the tip warns the reader before the
night out quietly turns into staying in.
"""

from pathlib import Path

ENTRY = 'Tip: Never sit on the bed in your going-out clothes; no night out survives that mattress.'


def validate(text: str) -> None:
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(words)}")
    # Single sentence: exactly one terminal period, at the end, and no
    # other sentence-ending punctuation anywhere in the line.
    if not text.endswith(".") or text.count(".") != 1 or "!" in text or "?" in text:
        raise ValueError("entry must be a single sentence ending in a period")


def main() -> None:
    validate(ENTRY)
    payload = ENTRY + "\n"
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(payload, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()
