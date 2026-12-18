#!/usr/bin/env python3
"""Write the one-sentence excuse entry to entry.txt.

The joke: the narrator never reached the meeting room, yet Kevin from
Accounting explained the meeting so completely in a stuck elevator that
the narrator genuinely believed they had already attended it. The excuse
therefore doubles as a compliment to Kevin and a complaint about him.
"""

import os
from pathlib import Path

ENTRY = (
    "I was trapped in an elevator with Kevin from Accounting, who "
    "explained our meeting so thoroughly I thought I'd attended."
)


def validate_length(entry: str) -> None:
    """Assert the entry fits the character and word caps."""
    assert 1 <= len(entry) <= 150, "entry must be 1-150 characters"
    assert len(entry.split()) <= 20, "entry must be at most 20 words"


def validate_single_sentence(entry: str) -> None:
    """Assert the entry is exactly one sentence on one line."""
    assert "\n" not in entry, "entry must be a single line"
    assert entry.endswith("."), "entry must end with a full stop"
    body = entry[:-1]
    assert not any(mark in body for mark in ".!?"), (
        "entry must be exactly one sentence"
    )


def output_dir() -> Path:
    """Resolve the output directory: MAKEFUN_OUTPUT_DIR, then OUT_DIR."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path.cwd() / "output"


def main() -> None:
    validate_length(ENTRY)
    validate_single_sentence(ENTRY)

    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
