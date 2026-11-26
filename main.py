"""Rejected Olympic Sports -- one-line entry.

The program writes a single funny one-line rejected Olympic sport to
entry.txt: a made-up event plausible enough to sound like a broadcast,
absurd enough to be funny, and short enough to quote in one breath.
"""

import os

LINE = (
    "Synchronized Sneezing: four athletes share one tissue box, "
    "scored on distance, timing, and who says 'bless you' first."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    # Gate: /output/entry.txt must be 1-200 UTF-8 chars, not only
    # whitespace. Write exactly the line, no trailing newline, so the
    # file holds precisely len(text) characters.
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text and text == text.strip()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
