#!/usr/bin/env python3
"""Entry script that validates and writes the bus excuse to entry.txt."""

import os
import re
from pathlib import Path

BUS_EXCUSE = (
    "Yeah, I drove right past you waving at 08:13 after my wing mirror caught "
    "that damp, twice-folded five—my farebox vetoed you."
)

MIN_CHARS = 1
MAX_CHARS = 280
END_PUNCT_RE = re.compile(r"[.!?]+")


def check_sentence(value: str) -> None:
    if not (MIN_CHARS <= len(value) <= MAX_CHARS):
        raise SystemExit(f"Invalid length: {len(value)} (must be {MIN_CHARS}-{MAX_CHARS})")
    if value != value.strip() or any(ch in value for ch in "\r\n\t"):
        raise SystemExit("Entry must be a single line with no leading/trailing whitespace or tabs")
    if value[-1] not in ".!?":
        raise SystemExit("Entry must terminate with sentence-ending punctuation")
    if len(END_PUNCT_RE.findall(value)) != 1:
        raise SystemExit("Entry must contain exactly one sentence")


def destination_path() -> Path:
    configured = os.getenv("MAKEFUN_OUTPUT_DIR", "").strip()
    root = Path(configured) if configured else Path("/output")
    return root / "entry.txt"


def run() -> None:
    check_sentence(BUS_EXCUSE)
    out = destination_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(BUS_EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    run()
