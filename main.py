"""One Line: The Moon's Review of Earth.

Writes a single line (at most 140 characters) in the Moon's voice
to /output/entry.txt, as the program/v1 harness requires.
"""

import os

# The review, in one line: two things only the Moon would notice
# (the tides it pulls, Earth's lights blinking on), then the sting —
# the one visit, the footprints, and the silence since. The punchline
# lands on the last word, and the whole line is 129 of 140 characters.
LINE = (
    "For four billion years I pulled your tides and watched your "
    "lights blink on; you visited once, left footprints, and never called."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
