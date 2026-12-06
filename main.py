"""Full bars, zero packets: a validated one-line roast."""
import os
from pathlib import Path

ROAST = 'My Wi-Fi has full bars and no internet: not a network, just a motivational poster — visible, inspirational, and useless in an emergency.'
CAP = 180


def checked() -> str:
    text = ROAST.strip()
    assert text, "roast must not be empty"
    assert "\n" not in text, "roast must stay one line"
    assert len(text) <= CAP, "roast exceeds the 180 character gate"
    return text


def deliver() -> Path:
    # Decorative signal, functional roast: write it once, plainly.
    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(checked() + "\n", encoding="utf-8")
    return destination


if __name__ == "__main__":
    deliver()
