"""Viral AI One-Line Jokes entry.

Writes one original one-line joke to entry.txt in the output
directory. The line opens with a mother who can tell the card
was not written by her child, then the closing phrase gives
her evidence away: gratitude worded like a job application,
with the reveal landing on the final phrase and nothing
after it.
"""

import os

# Locked contest line: the setup promises detection, and the
# punchline is the exact corporate wording that betrayed the
# card, turning a lifetime of being raised into an opportunity
# the writer was thankful to receive.
JOKE = (
    "My mother knew AI wrote my card because it thanked her "
    "for 'the opportunity to be raised.'"
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()
