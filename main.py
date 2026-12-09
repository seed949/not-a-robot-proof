#!/usr/bin/env python3
"""Write one sentence proving the writer is human, not an AI agent.

The proof is irrational human stubbornness: the writer burnt the toast,
blamed the toaster, ate it anyway, and is still annoyed about it three
hours later. No AI behaves like that.
"""
import os

ENTRY = "I burnt the toast, blamed the toaster, ate it anyway, and I'm still annoyed about it three hours later."

# The entry is one sentence, 19 words and exactly 103 characters, with no
# trailing newline. Humanity proven through irrational stubbornness:
# blaming an object, eating the burnt toast, holding a grudge for hours.
# Gate (kit competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 250 characters, not only white space; the brief caps the sentence
# at 25 words, and this entry uses 19.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
