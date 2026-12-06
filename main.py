"""Contest entry for "One Line, One Excuse".

One sentence excusing a game studio's latest delay, in a single breath:
dragons, emotional damages, and a final boss who keeps winning.
Writes the entry line to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "We're delaying the launch because the dragons unionised, the physics engine filed for emotional damages, and the final boss keeps winning the playtests."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
