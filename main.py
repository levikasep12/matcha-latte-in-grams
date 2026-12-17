#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams -- make.fun entry.

Writes one short iced matcha latte recipe, in grams, to
/output/entry.txt (the path the program/v1 harness gates on: UTF-8
text of 1 to 500 characters).

The recipe is fixed, hand-written text: deterministic by
construction, so two runs write the same bytes. Standard library
only, no network, no environment reads, and no dependence on the
working directory -- every path is resolved from this file's own
directory, except /output, which is the harness-provided output
mount.
"""

import os
from pathlib import Path

# The entry: every ingredient weighed in grams, plain whisking and
# layering steps, and one temperature plus ratio tip. The ratios are
# the classic cafe ones scaled to a home glass: 4g matcha whisked in
# 60g water (1:15), over 160g milk, sweetened with 12g syrup.
# Sifting first prevents the clumps whisking cannot fix; 75 degrees
# extracts sweetness without scorching the powder bitter; and the
# spoon layering is not just looks, it lets the first sip be milk
# and the last be matcha before the stir evens them out.
TEXT = (
    "Iced Matcha Latte: Sift 4g ceremonial matcha into a bowl. Add "
    "60g water at 75°C (hotter turns it bitter) and whisk in a fast W "
    "motion for 20 seconds until frothy, no clumps. Fill a glass "
    "with 120g ice, pour in 160g cold milk and 12g honey or sugar "
    "syrup, stir once. Slowly pour the matcha over the back of a "
    "spoon so it layers green on white. Stir, then drink. Tip: "
    "1g matcha to 15g water keeps it vivid, never swampy."
)

MAX_CHARS = 500


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = TEXT
    if not text.strip():
        raise SystemExit("entry text is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry text is {len(text)} chars, cap is {MAX_CHARS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars -> {path})")


if __name__ == "__main__":
    main()
