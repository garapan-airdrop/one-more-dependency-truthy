#!/usr/bin/env python3
"""Plead for exactly one more package, honestly this time, lockfile be damned."""

import os
from pathlib import Path

ENTRY = 'Just one more: a 12-byte package that checks if a value is truthy, plus its 400 transitive friends, who all brought their own build systems.'
GATE = 200


def deliver() -> Path:
    # The sealed gate counts characters, so refuse to ship an overlong text
    # rather than letting the grader trim the transitive friends away.
    if not 1 <= len(ENTRY) <= GATE:
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate is {GATE}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(deliver().read_text(encoding="utf-8"), end="")
