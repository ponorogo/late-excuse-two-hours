#!/usr/bin/env python3
"""Write the authored entry text to the output file.

Why the line works: it opens as a sincere confession ("Sorry, boss"),
stays painfully ordinary through the middle, then escalates with two
specific, embarrassing details -- waking up drooling, still hugging a
shoe like a teddy bear -- so the punchline lands exactly where the
message ends.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Sorry, boss—I'm two hours late. "
    "I sat down to put my shoes on and woke up drooling, hugging one like a teddy bear."
)


def main() -> None:
    word_count = len(ENTRY_TEXT.split())
    if word_count >= 25:
        raise ValueError(f"Entry must be under 25 words, got {word_count}")
    byte_count = len(ENTRY_TEXT.encode("utf-8"))
    if byte_count > 140:
        raise ValueError(f"Entry must be at most 140 bytes, got {byte_count}")

    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
