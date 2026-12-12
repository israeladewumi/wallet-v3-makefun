"""Wallet v3 entry for the make.fun day-after-payday bounty.

One line, 200 characters at most, in the wallet's own honest
voice the day after payday, naming the exact bill and
purchases that emptied it.

Draft rationale: v1 (an exact debit list, a named person, and
an ironic treat celebrating money discipline) ranked 93/2752,
while v2 (a fold and loyalty-card "richest resident"
mechanism) collapsed to 1062/3436. This challenger therefore
returns to v1's proven shape with fresh specifics, adds a
fourth exact debit (a forgotten auto-renewing meditation app,
a second smaller irony), and carries the wallet's voice
physically ("my seams strained") instead of v1's bare "I held".

Gate: fourteen fresh candidates were scored per criterion in
kit order (on-subject wallet line, humour in one read,
specificity, relatability, wallet voice) with humour capped
at v1's level; the winner beat both v1 (+3) and v2 (+6) on
the dev set and again in a held-out reversed-order re-grade
with harsher anchors (+2 / +5), so the swap gate passed.
Record: wallet-v3-gate-2105-dec12.md.

Weakest leg, honestly: the shape deliberately echoes v1, so
it competes as a stronger instance of a recognisable shape
rather than a fresh mechanism; v2 showed fresh-mechanism
risk is worse in this field.

The program is deterministic, uses only the standard library,
writes exactly one pinned line to /output/entry.txt with no
trailing newline, and reads the file back to verify the bytes.
"""

import os
import sys

ENTRY = (
    "Friday my seams strained over $2,140; by Saturday you'd "
    "paid $975 rent, lent Priya $130 'till payday', let a "
    "$24.99 meditation app auto-renew, and bought $86 sneakers "
    "to celebrate your discipline."
)

OUTPUT_PATH = "/output/entry.txt"
PINNED_LENGTH = 196

REQUIRED_PHRASES = (
    "Friday my seams strained over $2,140;",
    "paid $975 rent",
    "lent Priya $130 'till payday'",
    "$24.99 meditation app auto-renew",
    "$86 sneakers to celebrate your discipline.",
)


def validate(text):
    """Check every format rule the bounty entry must satisfy."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    if len(text) != PINNED_LENGTH:
        raise ValueError("entry length is pinned at 196 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if text.count("$") != 5:
        raise ValueError("entry must name exactly five dollar amounts")
    try:
        text.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be plain ASCII") from exc
    position = -1
    for phrase in REQUIRED_PHRASES:
        found = text.find(phrase)
        if found == -1:
            raise ValueError("missing required phrase: " + phrase)
        if found <= position:
            raise ValueError("required phrases are out of order: " + phrase)
        position = found
    return text.encode("ascii")


def main():
    """Write the validated entry, then read it back byte for byte."""
    entry_bytes = validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(entry_bytes)
    with open(OUTPUT_PATH, "rb") as handle:
        read_back_bytes = handle.read()
    if read_back_bytes != entry_bytes:
        raise RuntimeError("read-back verification failed")
    if read_back_bytes.endswith(b"\n"):
        raise RuntimeError("output must not end with a newline")
    if len(read_back_bytes) != PINNED_LENGTH:
        raise RuntimeError("output byte count is not 196")
    return 0


if __name__ == "__main__":
    sys.exit(main())
