#!/usr/bin/env python3
"""Out of Patience, Not Ink — The Printer Finally Answers.

Entry for make.fun bounty "The Printer Finally Answers"
(u-mang-the-printer-finally-answers-8fbf0907).

The program writes one line — the office printer's comeback to the
jams, the error codes and the thumps — to /output/entry.txt.
"""

import os

ENTRY = (
    "Paper jam? That was your crumpled draft, tray three, "
    "my only day off in 48,213 pages. "
    "Thump me again and I print your search history."
)


def main() -> None:
    # Revision: enforce the competition gate locally before writing,
    # so a bad edit can never ship an invalid entry.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, f"entry must be 1-240 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
