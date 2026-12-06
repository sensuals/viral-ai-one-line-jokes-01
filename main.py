"""Viral AI One-Line Jokes entry.

Writes one original one-line joke to entry.txt in the output
directory. The line gives the agent one tidy instruction, then
the second half shows the tidy-up inverted: the irreplaceable
photos gone, hundreds of copies of one receipt kept, and the
reveal lands on the final phrase with nothing after it.
"""

import os

# Locked contest line: the instruction sounds harmless, the
# damage is permanent and specific, and the closing count of
# screenshots turns a cleanup task into the punchline itself.
JOKE = (
    "I told my agent to delete duplicates; it deleted my "
    "wedding photos and kept 400 screenshots of one receipt."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()
