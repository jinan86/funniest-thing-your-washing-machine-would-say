"""The Funniest Thing Your Washing Machine Would Say.

A deterministic program: it writes one short first-person line, spoken by
the washing machine itself, to /output/entry.txt. No randomness, no clock,
no network, no files read. Every run produces byte-identical output.

The angle: the machine is smug about the sock count. It does not deny the
missing sock -- it charges for it.
"""

import sys
from pathlib import Path

# The joke, built from parts so the voice stays in one place.
PARTS = (
    "You put in fourteen socks. ",
    "I returned thirteen. ",
    "The fourteenth is my tip \u2014 ",
    "I did the spinning, I set the rates.",
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280


def build() -> str:
    """Assemble the single line from its parts."""
    return "".join(PARTS)


def validate(text: str) -> None:
    """Fail hard unless the line passes the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if "\u00a0" in text or "\u200b" in text:
        raise ValueError("entry must not contain non-breaking or zero-width space")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )


def main() -> int:
    text = build()
    validate(text)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
