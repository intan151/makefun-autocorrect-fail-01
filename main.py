#!/usr/bin/env python3
"""Funniest Autocorrect Fail entry: writes exactly one funny line to /output/entry.txt.

Deterministic, no network, no randomness.
"""

from pathlib import Path

ENTRY = "I texted my husband 'pick up milk on your way home' \u2014 autocorrect sent 'pick up Mike on your way home' and now a stranger named Mike is sitting in my kitchen."


def main() -> None:
    # Gate self-check (RULES.txt): 1-199 chars, not only whitespace, one line.
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
