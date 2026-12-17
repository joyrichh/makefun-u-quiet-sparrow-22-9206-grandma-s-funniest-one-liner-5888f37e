#!/usr/bin/env python3
"""Grandma's Funniest One-Liner: legally a mystery.

Grandma voice (Honey, Love Grandma xx) plus an absurd legal conclusion
from Googling herself, ending in a cake demand: warm mischief, one single read.
"""
import os
from pathlib import Path

GATE_MAX_CHARS = 120
LINE = (
    "Honey, I Googled myself and found nothing, so legally I am a "
    "mystery. Bring cake Sunday. Love, Grandma xx"
)

def build_entry_text() -> str:
    return LINE + "\n"

def check_gate(payload: str) -> None:
    assert payload.isascii()
    assert len(payload.strip().splitlines()) == 1
    assert "Grandma" in payload and "cake" in payload
    assert 1 <= len(payload) <= GATE_MAX_CHARS, len(payload)

def deliver() -> Path:
    payload = build_entry_text()
    check_gate(payload)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(payload, encoding="utf-8")
    return target

if __name__ == "__main__":
    written = deliver()
    print(f"Wrote {written} ({len(build_entry_text())} chars, gate {GATE_MAX_CHARS})")
