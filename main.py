"""Write the entry text: a cat's one-line formal resignation.

The cat resigns over ignored affection: it offered affection once,
at 3 a.m., and management was asleep. Formal register, deadpan sting,
one specific relatable friction, well under 25 words.
"""

import os

LINE = (
    "Effective today, I quit: my affection was offered once, at 3 a.m., "
    "and management had the audacity to be asleep."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and len(LINE.split()) <= 25
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
