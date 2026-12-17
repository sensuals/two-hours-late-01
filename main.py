"""Two Hours Late entry.

Writes one short text to /output/entry.txt: the message a worker
fires off to their boss after waking up two hours late. The text is
fixed, so every run in the no-network sandbox writes the same bytes.
"""

from pathlib import Path

ENTRY = (
    "Boss, sorry, I'm two hours late. I got fully dressed, sat on "
    "the bed 'for one minute' at 7:03, and woke up holding my shoes."
)
DESTINATION = Path("/output/entry.txt")
MAX_CHARS = 180
MAX_WORDS = 25


def check_entry(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry is over {MAX_WORDS} words")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def check_scenario(text: str) -> None:
    lowered = text.lower()
    if "boss" not in lowered:
        raise ValueError("entry must address the boss")
    if "two hours late" not in lowered:
        raise ValueError("entry must say two hours late")


def main() -> None:
    check_entry(ENTRY)
    check_scenario(ENTRY)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
