#!/usr/bin/env python3
"""The funniest one-line excuse for being late.

Writes one line (at most 200 characters) to /output/entry.txt.
"""

import os

LINE = (
    "A goose claimed the pavement, and I am not the kind of man "
    "who argues with a goose."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Gates: one line, 1-200 characters, a single sentence.
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must contain no newline"
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert LINE.count(".") == 1 and LINE.endswith("."), (
        "line must be exactly one sentence ending with a period"
    )
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"
    assert "  " not in LINE, "line must have no double spaces"

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
