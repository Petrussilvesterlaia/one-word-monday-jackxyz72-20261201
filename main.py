#!/usr/bin/env python3
"""One Word for Monday — entry program.

Writes a single invented name, "Vendra", to /output/entry.txt.

Vendra is an original coinage made for this bounty: it reads as a proper
name (not a description, a mood, or a joke), it is two syllables and easy to
say and remember after hearing it once, it sounds brisk rather than gloomy,
and it slides into ordinary sentences wherever Monday would go
("See you on Vendra", "Vendra morning", "Happy Vendra!").

The program is deterministic and uses only the Python standard library.
It validates the word before writing and verifies the file by reading it
back after writing.
"""

import os
import sys

WORD = "Vendra"
OUTPUT_PATH = "/output/entry.txt"


def validate(word):
    """Check the word against the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 20
    characters, not only white space. This entry is a single word, so it
    must also contain no whitespace at all.
    """
    if not isinstance(word, str):
        raise ValueError("word must be a string")
    if not word:
        raise ValueError("word must not be empty")
    if word != word.strip():
        raise ValueError("word must not start or end with whitespace")
    if len(word) < 1 or len(word) > 20:
        raise ValueError("word must be 1 to 20 characters, got %d" % len(word))
    if any(ch.isspace() for ch in word):
        raise ValueError("word must be a single word with no spaces")
    if not word.strip():
        raise ValueError("word must not be only whitespace")
    word.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return word


def verify_written(word):
    """Read /output/entry.txt back and check it holds exactly the word.

    The file must contain the word's UTF-8 bytes and nothing else:
    no trailing newline and no extra bytes.
    """
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    if raw != word.encode("utf-8"):
        raise ValueError("read-back mismatch: file does not hold the word exactly")
    return len(raw)


def main():
    word = validate(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(word)
    byte_count = verify_written(word)
    print("wrote %r (%d bytes) to %s" % (word, byte_count, OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
