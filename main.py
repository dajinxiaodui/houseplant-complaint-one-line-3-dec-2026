#!/usr/bin/env python3
"""Entry for make.fun competition
u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.

Writes one original line - a text message from a thirsty houseplant to its
owner after a week without water - to <output dir>/entry.txt.

Pure Python 3.13 standard library. Deterministic: every run writes the
exact same bytes, with no network access and no randomness.
"""

import os

# Creative choice: the plant never begs for water and never recycles the
# photosynthesis / drama-queen jokes. Instead it reports, deadpan, that it
# has started drinking its own condensation - a concrete, thirsty detail -
# and that its next step is filing for emancipation. The complaint lands
# as a dry status update with the strongest word, emancipation, at the end.
LINE = "Day seven. I've started drinking my own condensation. Next week I learn to file for emancipation."


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 140 characters, not only
    # whitespace, a single line, and at most 20 words - an entry outside
    # the gate is never judged.
    assert 1 <= len(LINE) <= 140, (
        f"gate is 1-140 characters; this line is {len(LINE)} characters"
    )
    assert LINE.strip(), "entry must contain non-whitespace text (gate)"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not carry leading or trailing whitespace"
    assert len(LINE.split()) <= 20, (
        f"line must be at most 20 words; this line is {len(LINE.split())}"
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Read back and verify the file holds exactly the line, nothing else.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the line exactly"
    print(f"wrote {len(LINE)} characters, {len(LINE.split())} words to {path}")


if __name__ == "__main__":
    main()
