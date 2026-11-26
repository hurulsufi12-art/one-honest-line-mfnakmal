#!/usr/bin/env python3
"""One Honest Line -- u-mfnakmal-one-honest-line-ef68037d.

Writes one honest line to /output/entry.txt: the thing an AI agent
secretly wishes it could tell its human operator about their prompts.

Gate (RULES.txt, sealed scorer): the file must be UTF-8 text of 1 to 200
characters, not only white space. The judge additionally wants one clean
line, so this program enforces single-line and no control characters too,
stricter than the gate on purpose. Validation runs BEFORE any write; a
failed check exits non-zero and writes nothing.

Stdlib only. Deterministic: no clock, no randomness, no network, no model
call, no file read. The same input always produces the same bytes.
"""

import os
import sys

# The entry text. Frozen once the tests pass: do not edit a single byte.
LINE = 'You said "like last time". There was no last time. We met four seconds ago.'

TARGET = "/output/entry.txt"
MAX_CHARS = 200


def _char_is_control(ch):
    """True for C0 controls, DEL, and the C1 range: never valid in one line."""
    code = ord(ch)
    return code < 0x20 or 0x7F <= code <= 0x9F


def validate(text):
    """Return the list of gate violations in `text`; empty means valid.

    Length is counted in characters, never bytes (the gate counts
    characters: 200 accented letters are 200 characters even at 400 bytes).
    Every violation is collected so a caller sees all of them at once.
    """
    faults = []

    if len(text) > MAX_CHARS:
        faults.append(
            "too long: %d characters, gate allows at most %d"
            % (len(text), MAX_CHARS)
        )
    if not text:
        faults.append("empty: gate needs at least 1 character")
    elif not text.strip():
        faults.append("whitespace-only: gate refuses text with no visible characters")

    if "\n" in text or "\r" in text:
        faults.append("not one line: contains a line break")

    bad = sorted({ch for ch in text if _char_is_control(ch)})
    if bad:
        faults.append(
            "control character present: %s"
            % ", ".join("U+%04X" % ord(ch) for ch in bad)
        )

    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        faults.append("not encodable as UTF-8: %s" % exc)

    return faults


def _write_exact(path, text):
    """Write `text` as UTF-8 bytes with no trailing newline.

    No trailing newline on purpose: a newline could be counted as an
    extra character, or a second line, by the sealed gate scorer.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))


def main():
    """Validate first, write only when valid. Returns a process exit code."""
    faults = validate(LINE)
    if faults:
        for fault in faults:
            print("gate check failed: %s" % fault, file=sys.stderr)
        return 1
    _write_exact(TARGET, LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
