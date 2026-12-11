#!/usr/bin/env python3
"""Entry program for "The Funniest One-Line Thing Your Laptop Said
Before Dying".

The program writes a single line of English text to /output/entry.txt:
the last words of a laptop dying at 1% battery with its screen
flickering. The laptop panics and bargains for its life, promising to
give up three habits its owner hates, and the sentence cuts off
mid-promise as the screen goes dark.

Bounty contract (kit RULES.txt): the sealed scorer accepts the entry
only if /output/entry.txt holds UTF-8 text of 1 to 120 characters,
not only white space. The line below is 95 characters.
"""
import os
from pathlib import Path

# The one-liner, assembled from its three beats so the joke structure
# stays readable: the panic hook (1% battery, flickering screen), the
# bargaining list (three promised reforms), and the cutoff.
HOOK = "WAIT—1%, screen flickering?"
PROMISES = "I'll stop the 3 a.m. updates, close Spotify, empty the trash."
CUTOFF = "I'll—"

LINE = f"{HOOK} {PROMISES} {CUTOFF}"

# Pin the assembled length: this exact wording is the gated entry text
# (95 of 120 characters). If a future edit changes any beat, this
# assertion fails instead of silently shipping different words.
assert len(LINE) == 95, f"entry text drifted: {len(LINE)} characters"


def check_scorer_gate(text):
    """Mirror the sealed scorer's Valid rule before writing.

    The gate accepts UTF-8 text of 1 to 120 characters that is not
    only white space, on a single line. Raising here is better than
    emitting an entry the scorer would mark invalid (Valid = 0),
    because an invalid entry is never judged.
    """
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    text.encode("utf-8")  # raises if the text is not encodable


def write_entry():
    """Write LINE to entry.txt inside the output directory."""
    check_scorer_gate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


def main():
    write_entry()


if __name__ == "__main__":
    main()
