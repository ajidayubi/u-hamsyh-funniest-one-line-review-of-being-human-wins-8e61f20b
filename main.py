#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one single-sentence product review of being human.

The review picks a small, specific everyday failure: a sneeze that
builds for ten seconds, cancels itself, and leaves its owner staring
at the sun like a confused sunflower. It closes with a two-star
rating, stays within 25 words, and fits the 180-character gate.
"""

import os
import sys

REVIEW = (
    "Being human means a sneeze can build for ten seconds, "
    "cancel itself, and leave me staring at the sun like a "
    "confused sunflower: \u2605\u2605\u2606\u2606\u2606"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_WORDS = 25
MAX_CHARS = 180
STAR_RATING = "\u2605\u2605\u2606\u2606\u2606"


def validate(review):
    """Check the review against the competition's stated caps."""
    if not 1 <= len(review) <= MAX_CHARS:
        raise ValueError(
            "review must be 1-%d characters, got %d"
            % (MAX_CHARS, len(review))
        )
    words = review.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            "review must be at most %d words, got %d"
            % (MAX_WORDS, len(words))
        )
    if not review.endswith(STAR_RATING):
        raise ValueError("review must close with its star rating")
    body = review[: -len(STAR_RATING)].rstrip(" :")
    if any(mark in body for mark in ".!?"):
        raise ValueError("review must be a single sentence")
    if "\n" in review or "\r" in review:
        raise ValueError("review must be one line")
    stars = [ch for ch in review if ch in "\u2605\u2606"]
    if len(stars) != 5:
        raise ValueError(
            "star rating must show five stars, got %d" % len(stars)
        )
    if not body or "  " in review or review != review.strip():
        raise ValueError("review must be non-empty with single spaces")
    return len(words), len(review)


def main():
    words, chars = validate(REVIEW)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)
    print(REVIEW)
    print("words=%d chars=%d" % (words, chars), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
