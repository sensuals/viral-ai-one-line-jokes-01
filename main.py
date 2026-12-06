"""Viral AI One-Line Jokes entry.

Writes one original one-line joke to entry.txt in the output
directory. The line builds the narrator up as the teacher, then
the last short sentence reverses who actually holds the skill,
so the setup, the turn, and the landing share one breath.
"""

import os

# Locked contest line: three short beats, the last one flips the
# narrator from instructor to the one who failed, and the reveal
# lands on the final word with nothing after it.
JOKE = (
    "I taught my brother to drive. He passed first try. "
    "I failed the refresher course."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()
