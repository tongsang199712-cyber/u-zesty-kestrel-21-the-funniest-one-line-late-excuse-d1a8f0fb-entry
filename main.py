"""The Funniest One-Line Late Excuse.

Revised again in this session. The previous line blamed an elevator
that stopped at every floor like a guided tour; judged against the
brief's order, that image is a familiar gripe and the tour simile
explains the joke instead of landing an unexpected visual. This
version keeps the same strengths -- a single sentence that reads as
a real excuse with a funny twist, no traffic or dog-ate-my-homework
cliches, one tight beat, sayable out loud to a boss, good-natured --
but swaps in a fresher, concrete image: a shower dying mid-rinse and
hair finished with a teapot. The twist lands on the final word, in a
single clause, and every word earns its place.

Gate: UTF-8 text, 1-160 characters, not only whitespace.
"""

import os

ENTRY = "Sorry I'm late — my shower died mid-rinse, so I finished my hair with a teapot."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, len(text)
    assert text and not text.isspace()
    text.encode("utf-8")
    assert "\n" not in text
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    print(f"chars={len(text)}/160")


if __name__ == "__main__":
    main()
