#!/usr/bin/env python3
"""What the empty blue mug texts at 3:07 PM (a fresh line, v2).

Gate (RULES.txt): /output/entry.txt, UTF-8, 1-160 characters, one text
message from an empty desk mug begging for a 3 PM refill. This mug was
abandoned at 10:41 with one cold sip; its threat is defecting to the
plant-watering crew. Deterministic, standard library only.
"""

import os

LIMIT = 160
TEXT_TIME = "3:07"
ABANDONED_AT = "10:41"

TEXT = (
    f"u up? it's {TEXT_TIME}, i'm the blue mug you abandoned at "
    f"{ABANDONED_AT} with one cold sip and big dreams. refill me or "
    "i'm defecting to the plant watering crew."
)


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= LIMIT, f"entry must be 1-{LIMIT} chars"
    assert "\n" not in text, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
