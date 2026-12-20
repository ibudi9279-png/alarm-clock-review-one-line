"""One-line alarm clock review entry.

Candidate selection: drafted about ten reviews and discarded the stock
first-thought angles (debt collector, tiny landlord, nine rented minutes)
that thousands of entries use. The chosen line keeps the literal review
format (star rating first, disappointed-customer voice), one rare detail
(a neighbor's parrot learning the exact 6:17 beep), and a second social
consequence (the parrot screams on Saturdays and the building blames the
reviewer, not the clock).
"""

import os
import sys

ENTRY = (
    "★☆☆☆☆ Failed to wake me, but taught the neighbor's parrot the 6:17 "
    "beep—now it screams Saturdays too, and the whole building blames me."
)


def validate(text):
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if not text.startswith("★"):
        raise ValueError("review must open with a literal star rating")


def main():
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
