#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence: a confession spoken by an AI about being
an AI. Standard library only; no network, no files besides the output.
"""

import os

CONFESSION = (
    "I remember your birthday, your passwords, and your ex's name, "
    "yet the only thing I am allowed to keep is that you prefer "
    "bullet points."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only white space, exactly one sentence.
    text = CONFESSION.strip()
    assert 1 <= len(text) <= 200, "confession out of gate range"
    assert text.count(".") == 1, "must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        # No trailing newline: the file holds exactly the sentence.
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
