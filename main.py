"""The Funniest One-Line Late Excuse.

Revised after the competition opened. The earlier draft leaned on a
cat asleep on the car keys; this version trades that familiar image
for a fresher one judged against the brief's order: a single sentence
that reads as a real excuse with a funny twist, no traffic or
dog-ate-my-homework cliches, one tight beat, sayable out loud to a
boss, and good-natured. Everyone has ridden an elevator that stopped
at every floor; calling it a guided tour of your own building lands
the twist in a single clause and every word earns its place.

Gate: UTF-8 text, 1-160 characters, not only whitespace.
"""

import os

ENTRY = "Sorry I'm late — my elevator stopped at every floor like it was giving me a guided tour of my own building."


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
