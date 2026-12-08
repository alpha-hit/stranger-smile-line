#!/usr/bin/env python3
"""One sentence that makes a stranger smile (round 2).

make.fun entry for competition
u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.

Round 1 ranked 1184 of 2004, so round 2 goes warmer and more vivid:
instead of a compliment about the smile itself, the sentence paints a
small, specific scene -- someone humming while the kettle boils and
dancing while the toast pops -- and then turns the camera on the reader:
that very smile just made a complete stranger's whole day. The warmth
lands because the scene is ordinary and the payoff is personal: the
reader is the stranger whose day was made.

The line is computed, not hard-coded: the program counts the words in
its own template (the {words} placeholder counts as one word, exactly
like the number that replaces it) and fills the real count in, so the
sentence is always true about itself. Deterministic: the same source
always produces the same line.

Writes the one-sentence entry to /output/entry.txt and prints it.
The sentence is original work, written for this entry.
"""

import os
from pathlib import Path

TEMPLATE = (
    "You have the exact smile of someone who hums while waiting for "
    "the kettle, dances while the toast pops, and just made a complete "
    "stranger's whole day in exactly {words} words."
)


def build_line() -> str:
    """Fill the template with its own true word count."""
    word_count = len(TEMPLATE.split())
    line = TEMPLATE.format(words=word_count)
    # The number token replaces the placeholder one-for-one, so the
    # finished line has exactly the word count it claims.
    assert len(line.split()) == word_count
    return line


def validate_line(line: str) -> None:
    """Check the finished line is exactly one sentence, as required."""
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.endswith("."), "entry must end with a period"
    assert line.count(".") == 1, "entry must be exactly one sentence"
    assert len(line) < 280, "entry must stay under 280 characters"
    assert len(line.split()) >= 10, "entry should be a real sentence"


def main() -> None:
    line = build_line()
    validate_line(line)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
