#!/usr/bin/env python3
"""Out-of-office auto-reply: a one-line make.fun entry."""

from pathlib import Path

PARTS = [
    "I am currently out of the office,",
    "recharging my will to live.",
    "Your email has been filed under",
    "'things I will pretend I never saw.'",
    "Back Monday, probably.",
]

ENTRY = " ".join(PARTS)

LIMIT = 200


def _within_limit(text: str, limit: int = LIMIT) -> str:
    """Keep the entry inside the competition's character limit."""
    if len(text) > limit:
        raise ValueError(f"entry is {len(text)} chars, over the {limit} limit")
    return text


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(_within_limit(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
