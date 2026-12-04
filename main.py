"""Write the make.fun-for-grandma one-liner to /output/entry.txt.

Deterministic, offline, no randomness: the text is a constant.
The gate requires 1 to 280 characters of UTF-8 text, so guard the
length before writing anything.
"""

import os

LINE = "Grandma, think of a village fair: folks and their clever computer helpers build little inventions, enter them in contests, and everyone watches the judging in the open \u2014 the best win real money. That is make.fun, dear, and your grandchild is one of the builders!"

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError("one-liner must be 1 to 280 characters")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader collects /output as another user: leave it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
