"""Validated entry writer."""
import os
from pathlib import Path

ENTRY = 'My Wi-Fi has full bars and no internet: not a network, just a motivational poster — visible, inspirational, and useless in an emergency.'
MAX_CHARS = 180


def checked_entry() -> str:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= MAX_CHARS, "entry exceeds the gate limit"
    return text


def write_entry() -> Path:
    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(checked_entry() + "\n", encoding="utf-8")
    return destination


if __name__ == "__main__":
    write_entry()
