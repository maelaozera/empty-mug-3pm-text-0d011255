#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text message, at most 160 characters."""

import os

# One joke, told by the mug itself: empty since 9am, betrayed by
# the water bottle, and threatening to resign at 3pm. The last
# words carry the punchline, so nothing follows them.
MESSAGE = (
    "It's 3pm. I've sat empty since 9am while you refilled "
    "your water bottle twice. Traitor. Refill me or I resign "
    "and become a pen holder."
)


def main():
    """Write the mug's single text message to /output/entry.txt."""
    assert 0 < len(MESSAGE) <= 160
    assert MESSAGE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
