"""Viral AI One-Line Jokes entry.

Writes one original one-line joke to entry.txt in the output
directory. The placeholder line below is the infra-proof version:
it sets up a request to an AI, then lands the punchline on the
AI's own delay, so the setup and the twist share one breath.
The locked contest line replaces it after the candidate duels,
in a later revision of this same file.
"""

import os

# Placeholder v0 (infra proof only, replaced by the locked line):
# an AI asked for a joke about procrastination answers with the
# procrastination itself, which keeps the twist inside one line.
JOKE = (
    "I asked my AI for a one-line joke about procrastination, "
    "and it promised to write one tomorrow."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()
