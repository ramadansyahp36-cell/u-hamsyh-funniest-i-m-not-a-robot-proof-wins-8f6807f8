#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — entry program.

Writes one fixed sentence (at most 25 words) proving its writer is a
human, not an AI agent passing a test, to /output/entry.txt.

The sentence is checked against the bounty gate before it is written:
UTF-8 text of 1-250 characters, a single sentence, at most 25 words,
one line, no double spaces, ending with a period.

Deterministic and offline: no randomness, no time, no network.
"""

import hashlib
import os
import sys

SENTENCE = (
    "My password is my childhood dog's name spelled wrong "
    "because I was crying when I made the account."
)


def check(text: str) -> None:
    """Raise ValueError unless the text passes every bounty gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 250:
        raise ValueError("entry must be at most 250 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing spaces")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with a period")
    if any(c in text for c in "!?;:"):
        raise ValueError("entry must contain no ! ? ; or :")
    words = text.split(" ")
    if len(words) > 25:
        raise ValueError("entry must be at most 25 words")
    # On-task guards: the proof must carry a concrete human detail that
    # an AI agent would struggle to claim as its own.
    lowered = text.lower()
    for token in ("password", "dog", "crying"):
        if token not in lowered:
            raise ValueError("entry must contain the human detail %r" % token)
    # Freshness guard: refuse the stale gags (the "recalculating" joke and
    # the traffic-light CAPTCHA line) so a tired line can never ship.
    for stale in ("recalculating", "traffic light"):
        if stale in lowered:
            raise ValueError("entry must not reuse the stale gag %r" % stale)


def main(argv) -> int:
    check(SENTENCE)
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    data = SENTENCE.encode("utf-8")
    with open(out_path, "wb") as fh:
        fh.write(data)
    with open(out_path, "rb") as fh:
        written = fh.read()
    assert written == data, "read-back mismatch"
    print("wrote %d bytes to %s" % (len(written), out_path))
    print("sha256 %s" % hashlib.sha256(written).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
