#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You — make.fun entry.

The contest asks for one line, at most 120 characters: the honest
review the entrant's cat would give them as its human. The entry is
at most 120 characters on one line; the assert below enforces that
before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 116 characters — the cat's two-star review of its human.
ENTRY = "★★☆☆☆ — Feeds me late, shuts doors mid-zoom, treats my 3 a.m. concert like a crime. The laptop bed is the only perk."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 120
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
