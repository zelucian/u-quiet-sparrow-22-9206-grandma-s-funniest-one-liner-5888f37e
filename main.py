#!/usr/bin/env python3
"""Grandma's Funniest One-Liner.

Writes one grandma text (at most 120 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt,
and prints it so local runs show the same text.
"""
import os

# Grandma typing: caps lock for the greeting, then she finds the key.
# Grandma voice: she signs a text like a letter, "Love, Gran".
# Grandma mischief: an accident she is clearly enjoying too much.
# Grandma's kitchen: her meatloaf recipe is the real dating profile.
# Grandma timing: three suitors, one proposal, one deadpan "maybe".
# Grandma economy: one read, no setup a grandchild must decode.
# Grandma gate: the whole text must fit inside 120 characters.
ENTRY = (
    "HELLO DEAR, I joined a dating app by accident. Three men want "
    "my meatloaf recipe, one proposed. I said maybe. Love, Gran"
)


def main():
    # The gate counts characters, so guard the line before writing.
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass  # local run without /output permission: stdout already has it


if __name__ == "__main__":
    main()
