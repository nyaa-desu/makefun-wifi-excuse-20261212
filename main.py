"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes a single line, in the router's own voice, to /output/entry.txt.

The excuse is technically honest: microwave ovens leak broadband noise
right across the 2.4 GHz band, so a neighbor reheating leftovers can
genuinely knock a router off the air. All the router can do about it
is blink its amber status light and wait -- hence the confession.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

LINE = (
    "I didn't drop you \u2014 your neighbor's microwave started shouting "
    "on my 2.4 GHz band, and in a crisis all I know how to do is "
    "blink orange and leave."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
