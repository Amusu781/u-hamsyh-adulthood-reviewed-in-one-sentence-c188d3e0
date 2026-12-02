#!/usr/bin/env python3
"""Write the one-sentence adulthood review entry to entry.txt.

The entry is a single-line product review of being an adult, written
for make.fun's "Adulthood, Reviewed in One Sentence" bounty.
Python 3 standard library only; no network access.
"""

import os

ENTRY = (
    "Adulthood cost me one childhood and bills me monthly for it; "
    "my knees gave it one star and asked for a refund."
)

MAX_WORDS = 25
MAX_BYTES = 160


def main():
    out = os.environ.get("MAKEFUN_OUT", "/output")
    # Create the output directory first, then clear only its contents.
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)

    text = ENTRY.strip()

    # Gate assertions, matching RULES.txt: one sentence, at most 25 words,
    # a single line of plain text, 1 to 160 characters, not only whitespace.
    # The sentence stages one transaction (a childhood paid, then billed
    # monthly), one count ("one childhood"), and ends on a second actor's
    # verdict: the knees hand out the one star and ask for the refund.
    assert text, "entry must not be blank"
    assert text == ENTRY.strip(), "entry must have no stray whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "http" not in text and "://" not in text, "entry must have no links"
    assert text.endswith("."), "entry must be one sentence ending in a period"
    assert text.count(".") == 1, "entry must contain exactly one sentence"
    assert "?" not in text and "!" not in text, "entry must be one sentence"
    words = text.split()
    assert len(words) <= MAX_WORDS, (
        f"entry is {len(words)} words, over the {MAX_WORDS}-word cap"
    )
    size = len(text.encode("utf-8"))
    assert 1 <= size <= MAX_BYTES, f"entry is {size} bytes, outside 1-160"

    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

    print(f"wrote entry.txt: {len(words)} words, {size} bytes")
    print(text)


if __name__ == "__main__":
    main()
