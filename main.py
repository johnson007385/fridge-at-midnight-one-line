#!/usr/bin/env python3
"""One Line: The Fridge at Midnight -- make.fun entry.

The line treats the midnight fridge run as an excavation: the setup
("excavate ... like an archaeologist") promises something ancient and
careful, then the payoff drops the dignity -- the artifact gets eaten
if it passes the smell test. That is the exact late-night scene
(old leftovers, expiry doubt, the sniff before committing), the
surprise is the absurd comparison plus the smell-test standard, and
the punchline lands on the final words with no word wasted. It avoids
the stock fridge moves (sad light, diet vow, snack raid) entirely.

Chosen from nine drafted candidates judged against the published
brief; runners-up included cake with the fridge as a silent witness
and leftovers given five minutes of privacy to turn into snacks,
both beaten on economy and freshness of angle.

Deterministic: Python stdlib only, no randomness, no wall clock,
no network, no model calls. Every run writes the same line.
"""

import os
from pathlib import Path

ENTRY = (
    "At midnight I excavate the fridge like an archaeologist and eat "
    "the artifact if it passes the smell test."
)


def main() -> None:
    # Gate: /output/entry.txt, UTF-8, 1-280 characters, not only
    # whitespace; the task asks for one sentence on one line.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY == ENTRY.strip(), "no edge whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "one line only"
    assert ENTRY.strip(), "not only whitespace"
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "one sentence"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
