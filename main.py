"""Entry for make.fun's "The Cat's One-Line Resignation Letter" bounty.

Writes one single line, at most 25 words, to entry.txt in the output
directory (1-200 characters): a house cat formally resigning from
its job of living with its human. The same bytes are written on
every run.

The register is the joke: the cat addresses its human as "staff" and
files its real grievances as workplace complaints -- the 6 a.m. yowl
was a meeting request nobody honoured, the litter box remains
unreviewed, and the sunbeam (its office) has been reassigned. Three
relatable frictions, one deadpan corporate voice, no stock box or
knocking-things-off-tables gag.
"""

import os

TEXT = (
    "Dear staff, I resign: the 6 a.m. yowl was a meeting request, "
    "the litter box remains unreviewed, and my sunbeam has been reassigned."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert len(text.split()) <= 25, "entry must be at most 25 words"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
