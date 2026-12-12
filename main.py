#!/usr/bin/env python3
"""One-line Moon review of Earth for make.fun
u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.

Writes the line to /output/entry.txt after checking it against the
entry gate: UTF-8 text, 1-140 characters, not only whitespace, one
line, no links or lists.

The line is written to the judge brief: (1) one line in the Moon's
voice reviewing Earth; (2) concrete Moon-specific observations --
the tides it pulls twice a day and the footprints left in its dust
in 1969 -- rather than generic space poetry; (3) wit with an
emotional sting: after that single visit, Earth never called again;
(4) quotable, in a plain rhythm worth repeating; (5) original,
built on the Moon's daily labour against Earth's one visit.
"""

import os
import sys

ENTRY = (
    "Twice a day I pull your tides in; you came once in 1969, "
    "left footprints in my dust, and never called again."
)


def check_entry(text: str) -> str | None:
    """Return an error message if the entry fails the gate, else None.

    Gate: non-empty and not only whitespace, at most 140 characters,
    no leading or trailing whitespace, exactly one line, plain ASCII
    (English letters and basic punctuation), and no links or lists.
    """
    if not text:
        return "entry is empty"
    if not text.isascii():
        bad = sorted({ch for ch in text if not ch.isascii()})
        return f"entry is not plain ASCII; offending character(s): {bad!r}"
    if not text.strip():
        return "entry is only whitespace"
    if len(text) > 140:
        return f"entry is {len(text)} characters, over the 140 limit"
    if text != text.strip():
        return "entry has leading or trailing whitespace"
    if "\n" in text or "\r" in text:
        return "entry is not one line"
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        return "entry contains a link"
    if text.startswith(("- ", "* ", "1. ")):
        return "entry looks like a list"
    return None


def main() -> int:
    text = ENTRY.strip()
    error = check_entry(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the entry exactly as-is: no trailing newline, no extra
    # whitespace, so the file holds the one line and nothing else.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Round-trip check: read the bytes back and confirm they decode
    # to the same text, so a silent write failure cannot pass.
    with open(path, "rb") as f:
        written = f.read()
    # ASCII entry => byte length must equal character count exactly;
    # this also catches a stray trailing newline sneaking in.
    expected_bytes = len(text.encode("utf-8"))
    if len(written) != expected_bytes or written.decode("utf-8") != text:
        print(
            f"written bytes ({len(written)}) do not match the entry "
            f"({expected_bytes} bytes expected, no trailing newline)",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(text)} characters ({len(written)} bytes) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
