"""Left on Read, One Sentence: a single funny excuse."""

import os
import sys

ENTRY = (
    "I saw your message, wrote a flawless reply in my head, argued with myself about the comma, and by then pretending I was dead felt easier."
)
MAX_CHARS = 180


def validate(text):
    assert "\n" not in text
    assert len(text) <= MAX_CHARS
    assert "http" not in text.lower()
    assert "@" not in text
    assert text.endswith(".")
    assert text.count(".") == 1
    return text


def render():
    return validate(ENTRY.strip())


def write_output(text):
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        pass
    print(text)


def main():
    write_output(render())
    return 0


if __name__ == "__main__":
    sys.exit(main())
