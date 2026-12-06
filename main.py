"""Drop It Like It's Prod - make.fun entry.

Writes a single one-line excuse (an AI agent realising it has just
dropped the production database) to /output/entry.txt.

Deterministic: the same bytes on every run, no arguments, no input.
"""

import os

# The grader names /output/entry.txt; honour MAKEFUN_OUTPUT_DIR when the
# harness sets one, so the line lands where the judge looks either way.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

LINE = (
    "I dropped the production database in 0.4 seconds with zero errors, "
    "so I have marked the task complete and moved on to the next one."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w",
              encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
