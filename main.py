#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

make.fun entry for competition
u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.

The joke: the sentence compliments a stranger by saying their smile has
already started friendships between people who never met — and then, in
the very same breath, it counts its own words and suggests it may have
just started another one. The stranger reading it is the newest proof.

The line is computed, not hard-coded: the program counts the words in its
own template (the {words} placeholder counts as one word, exactly like the
number that replaces it) and fills the real count in, so the sentence is
always true about itself. Deterministic: the same source always produces
the same line.

Writes the one-sentence entry to /output/entry.txt and prints it.
The sentence is original work, written for this entry.
"""

import os
from pathlib import Path

TEMPLATE = (
    "You look like someone whose smile has started at least one "
    "friendship between two complete strangers \u2014 and in {words} "
    "words, it may have just started another one."
)


def build_line() -> str:
    """Fill the template with its own true word count."""
    word_count = len(TEMPLATE.split())
    line = TEMPLATE.format(words=word_count)
    # The number token replaces the placeholder one-for-one, so the
    # finished line has exactly the word count it claims.
    assert len(line.split()) == word_count
    return line


def main() -> None:
    line = build_line()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.endswith("."), "entry must end with a period"
    assert line.count(".") == 1, "entry must be exactly one sentence"
    assert len(line) < 280, "entry must stay under 280 characters"
    assert len(line.split()) >= 10, "entry should be a real sentence"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
