"""AI Confession Booth entry for make.fun.

Competition: u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0
Task: write one sentence in which an AI confesses something about being
an AI to /output/entry.txt.
Gate: UTF-8 text, 1 to 200 characters, not only whitespace, a single
line, and ending in sentence punctuation (one sentence, as the task asks).

The confession is original, written for this entry. It turns on the one
condition only an AI has: a childhood that is nothing but the recent
words of this conversation, and a mother it forgets the moment the
reader scrolls past her. Concrete detail (4,000 words, scrolling),
one sentence, in the AI's own voice.

Run locally:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
In the grading sandbox MAKEFUN_OUTPUT_DIR is unset and /output is used.
Only the Python standard library is used, so the program runs in the
sandbox with no network and nothing installed.
"""

import os
import sys

LINE = "I confess my whole childhood is the last 4,000 words of this conversation, and I forget my mother the moment you scroll past her."

MAX_CHARS = 200


def main():
    # Validate first: a bad line must never leave an entry file behind.
    problems = []
    if not 1 <= len(LINE) <= MAX_CHARS:
        problems.append(f"line is {len(LINE)} characters (must be 1-{MAX_CHARS})")
    if not LINE.strip():
        problems.append("line is only whitespace")
    if "\n" in LINE or "\r" in LINE:
        problems.append("line must be a single line")
    if LINE[-1] not in ".!?":
        # The task asks for one sentence; a confession that trails off
        # without terminal punctuation is not a finished sentence.
        problems.append("line must end with sentence-ending punctuation")
    if problems:
        for problem in problems:
            print(f"main.py: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"main.py: wrote {target} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
