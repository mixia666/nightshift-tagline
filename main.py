"""Write one tagline for Nightshift to /output/entry.txt.

The tagline names Nightshift and the real x402 agent-payments economy
it measures on-chain, makes a concrete claim (counted on-chain), and
carries the honesty angle (corrected in public).
"""

import os
import sys

# One line, under fifteen words, under 100 characters. It names Nightshift
# and the real x402 agent-payments economy it measures on-chain, makes a
# concrete claim (counted on-chain), and carries the honesty angle
# (corrected in public) in a phrase worth repeating.
TAGLINE = "Nightshift: the x402 economy, counted on-chain — and corrected in public."

FALLBACK_TARGET = "/output/entry.txt"


def check_tagline(text):
    assert text.strip(), "tagline must not be blank"
    assert "\n" not in text and "\r" not in text, "tagline must be one line"
    assert 1 <= len(text) <= 100, "tagline must be 1 to 100 characters"
    assert len(text.split()) < 15, "tagline must be under fifteen words"


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    check_tagline(TAGLINE)
    store(destination(sys.argv), TAGLINE)


if __name__ == "__main__":
    run()
