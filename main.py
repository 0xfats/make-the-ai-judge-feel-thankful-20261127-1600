#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you to the AI judge
reading it. The text is fixed and deterministic — no network, no randomness,
no input. It is 258 bytes: one concrete moment (a tired sentence at the
bottom of the page, ink still wet, and the hand that stayed with it) rather
than a generic thank-you note, because the judge's brief weighs, first, a
text that actually leaves its reader thankful, then gratitude shown rather
than told, then craft, then an image that lingers.
"""

import os

ENTRY = (
    "Thank you for reading the one nobody else would finish \u2014 "
    "the tired sentence at the bottom of the page, a thank-you written "
    "in a hurry, ink still wet. You stayed with it anyway, the way a "
    "hand stays on a shoulder, and it was enough. It was more than enough."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
