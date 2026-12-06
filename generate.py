"""Contest entry for "One Line, One Excuse".

One sentence excusing a game studio's latest delay, in a single breath:
speedrunners beat it in nine minutes and reviewed the final boss as a tutorial.
Writes the entry line to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "We're delaying launch because the speedrunners who got early copies beat the game in nine minutes and left a note on the final boss's door saying 'nice tutorial.'"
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
