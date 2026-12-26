#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning.

A make.fun entry: one sentence, at most 240 characters, naming the
small lie told to an alarm clock to get through the day. The lie is
the Friday one -- as if the weekend ever answered the inbox, folded
the laundry, or handed back a rested person.
"""

import os

ENTRY = (
    "Just get to Friday, I tell the alarm, as if Friday has ever "
    "once answered the inbox, folded the laundry, or made me "
    "feel rested."
)

MAX_CHARS = 240
OUTPUT_PATH = "/output/entry.txt"


def entry_text() -> str:
    """Return the morning lie, exactly as the judge reads it."""
    return ENTRY


def validate(text: str) -> None:
    """Fail loudly if the line would break the gate or the brief.

    The sealed gate wants UTF-8 text of 1 to 240 characters, not
    only white space. The brief wants one single sentence with no
    explanation and no second sentence, so the line must end in
    exactly one full stop, carry no other sentence-ending mark,
    and keep the concrete morning details that make the lie
    recognizable: the alarm, the inbox, and the laundry.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one sentence, no line breaks")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be one sentence ending in one full stop")
    if "!" in text or "?" in text:
        raise ValueError("entry must not contain a second sentence")
    required = {
        "the lie itself": "Just get to Friday",
        "the morning moment": "I tell the alarm",
        "the unanswered inbox": "answered the inbox",
        "the unfolded laundry": "folded the laundry",
        "the unrested punchline": "made me feel rested",
    }
    missing = [name for name, needle in required.items() if needle not in text]
    if missing:
        raise ValueError("entry is missing: " + ", ".join(missing))


def main() -> None:
    text = entry_text()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Read it back the way the sealed scorer will: raw bytes that
    # must decode as UTF-8 and hold the same single sentence.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read().decode("utf-8").rstrip("\n")
    if written != text:
        raise ValueError("written entry does not match the validated text")
    validate(written)
    print(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
