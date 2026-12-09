#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes a single sentence (25 words at most) to /output/entry.txt:
a proof that its writer is a human, built from one concrete,
embarrassing childhood memory no AI agent could honestly claim.
"""

import os

# The proof: one sentence, 25 words, one breath.
# A robot can assert it is human; it cannot have fallen off a bike
# at nine and cried harder about the dropped ice cream than the blood.
LINE = (
    "I fell off my bike at nine, cried harder about the dropped ice "
    "cream than the bleeding knee, and I can still taste the gravel."
)


def main() -> None:
    words = LINE.split()
    assert len(words) <= 25, f"line is {len(words)} words, over the 25-word limit"
    assert 1 <= len(LINE.encode("utf-8")) <= 250, "line outside the 1-250 character gate"
    assert LINE.count(".") == 1, "entry must be a single sentence"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
