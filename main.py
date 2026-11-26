#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — one-line error message entry.

Writes the entry line to /output/entry.txt.
"""

LINE = "Error: token budget exhausted mid-sentence. I would apologise, but this apology alone costs 12 tokens."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
