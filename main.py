#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake.

The competition gate reads /output/entry.txt and accepts 1-700 characters.
This program is deterministic: it always writes the same letter.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 700

LETTER = """Hey,

I know that hollow, sick feeling: refreshing the balance like staring
might undo it, replaying the click, calling yourself an idiot
in a voice you'd never use on me. I did the same, then told nobody
for a week.

The one lesson worth keeping isn't "never risk again." It's this:
write your rule down while it still stings, before pride rewrites
the story. Mine became: if I can't say in one calm sentence why I'm
buying, I close the app and wait a day.

This mistake cost money. It doesn't get to cost you your nerve too.
Put the phone face-down, eat, sleep. No revenge trade tonight.
Tomorrow we'll look together, slower — and you'll be someone who
can learn this.

Still here,
Me"""


def validate(text: str) -> int:
    """Return the character count, rejecting anything outside the gate."""
    count = len(text)
    if not MIN_CHARS <= count <= MAX_CHARS:
        raise ValueError(
            f"letter must be {MIN_CHARS}-{MAX_CHARS} characters, got {count}"
        )
    if text != text.strip() or "\n\n\n" in text:
        raise ValueError("letter must have no stray leading/trailing blank lines")
    return count


def main() -> None:
    text = LETTER.strip()
    count = validate(text)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {count} characters to {OUTPUT_PATH}")
    print(text)


if __name__ == "__main__":
    main()
