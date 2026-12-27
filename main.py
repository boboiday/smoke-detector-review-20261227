#!/usr/bin/env python3
"""Write the smoke detector's restaurant review to /output/entry.txt."""

from pathlib import Path

REVIEW = (
    "★☆☆☆☆ Front-row seat for the garlic bread's cremation. "
    "I raised concerns; chef stood on a chair, "
    "swatted me with a dish towel, then pulled my battery."
)

OUT_DIR = Path("/output")
OUT_FILE = OUT_DIR / "entry.txt"
CHAR_CEILING = 180


def main() -> None:
    if len(REVIEW) > CHAR_CEILING:
        raise SystemExit(
            f"Alarm: the review smolders at {len(REVIEW)} characters, "
            f"past the {CHAR_CEILING}-character limit."
        )
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_bytes((REVIEW + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
