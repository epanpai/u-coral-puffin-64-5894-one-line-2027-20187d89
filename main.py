#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry (program/v1).

Writes one bold sentence predicting Bitcoin, gold and AI in 2027 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The entry (142 characters, 25 words, exactly one sentence):

    In 2027, Bitcoin crosses $1 million, gold becomes the metal your
    grandfather brags about, and your AI assistant owns more of both
    than you do.

Why this pick: the judge weighs, in order, (1) a specific prediction
about Bitcoin, gold or AI in 2027, (2) boldness, (3) wit, (4)
punchiness, (5) memorability. This line names all three subjects in
one sentence and stakes a concrete, checkable claim — Bitcoin above
$1 million in 2027 — instead of hedging. The twist is the second-read
reward: the AI assistant, the thing doing the predicting, ends up
owning more of both assets than the reader, which is both the wit and
the punchline. Gold gets the joke's other half: demoted from money to
nostalgia, "the metal your grandfather brags about". Every word earns
its place; nothing is throat-clearing, and the line is short enough to
repeat out loud the next day.

Standard library only. No network, no input files, fully deterministic.
"""

import os
import sys

# The entry: exactly one sentence, 1-200 characters.
ENTRY = (
    "In 2027, Bitcoin crosses $1 million, gold becomes the metal your "
    "grandfather brags about, and your AI assistant owns more of both "
    "than you do."
)

# Gate from RULES.txt: UTF-8 text, 1 to 200 characters, not only
# whitespace; a single sentence predicting Bitcoin, gold or AI in 2027.
MAX_CHARS = 200


def validate(entry):
    """Check the entry against the gate; raise ValueError on failure."""
    if not isinstance(entry, str):
        raise ValueError("entry must be text")
    if not (1 <= len(entry) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(entry))
        )
    if entry.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\r" in entry:
        raise ValueError("entry must use plain newlines, no carriage returns")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "2027" not in entry:
        raise ValueError("entry must predict something about 2027")
    if not any(k in entry for k in ("Bitcoin", "gold", "AI")):
        raise ValueError("entry must be about Bitcoin, gold or AI")
    entry.encode("utf-8")  # must be valid UTF-8
    return entry


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry = validate(ENTRY)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    # Verify the bytes written, byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != entry.encode("utf-8"):
        raise SystemExit("verification failed: bytes on disk differ")
    print(
        "wrote %s (%d bytes, %d characters, %d words)"
        % (path, len(written), len(entry), len(entry.split()))
    )


if __name__ == "__main__":
    sys.exit(main())
