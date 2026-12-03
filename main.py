#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes exactly one sentence -- a brutally honest, slightly unpopular
truth about everyday life -- to /output/entry.txt.
Deterministic: the same line every run. Pure standard library only.
"""

import os
import sys

TRUTH = (
    "Most people don't want the truth, they want a version of it "
    "that lets them keep doing exactly what they're already doing."
)

MAX_CHARS = 200


def validate_truth(text: str) -> None:
    """Check the truth is exactly one line and 1 to 200 characters.

    Exits non-zero with a clear error if the check fails, so a bad
    line never reaches the output file.
    """
    lines = text.splitlines()
    if len(lines) != 1:
        print(
            f"error: truth must be exactly one line, got {len(lines)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if not text.strip():
        print("error: truth must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if len(text) > MAX_CHARS:
        print(
            f"error: truth must be at most {MAX_CHARS} characters, "
            f"got {len(text)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if text != text.strip():
        print("error: truth must not start or end with whitespace",
              file=sys.stderr)
        sys.exit(1)
    if text.count(".") != 1 or not text.endswith("."):
        print("error: truth must be exactly one sentence ending in a period",
              file=sys.stderr)
        sys.exit(1)


def main() -> None:
    validate_truth(TRUTH)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(TRUTH + "\n")


if __name__ == "__main__":
    main()
