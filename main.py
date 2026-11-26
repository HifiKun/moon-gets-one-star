#!/usr/bin/env python3
"""The Moon Gets One Star.

Writes a one-star review of the Moon to /output/entry.txt for the
make.fun bounty "The Moon Gets One Star"
(u-eager-stork-81-9647-the-moon-gets-one-star-768236e5).

The review is a single line of at most 120 characters, as the gate
requires. It complains about the Moon itself: the new moon vanishes
for days, then the full moon shows up like nothing happened.
"""

import os

REVIEW = (
    "One star. Disappears for days without texting, "
    "then shows up full like nothing happened. Gaslighting."
)


MAX_CHARS = 120


def main() -> None:
    # Enforce the gate ourselves: 1 to 120 characters, not only whitespace.
    if not 1 <= len(REVIEW) <= MAX_CHARS or not REVIEW.strip():
        raise ValueError(
            f"review must be 1-{MAX_CHARS} non-blank characters, "
            f"got {len(REVIEW)}"
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(f"Wrote {len(REVIEW)} characters to {path}")


if __name__ == "__main__":
    main()
