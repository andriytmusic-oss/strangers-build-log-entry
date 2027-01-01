#!/usr/bin/env python3
"""Write the strangers build log exactly as the site issued it.

build.txt beside this file holds the_build word for word, stamps
included, refreshed after each further day of the three-day build.
"""
import os
import re
import sys


def check(text: str) -> str:
    """Return why the build log is unfit to enter, or '' if it is fit."""
    if not 1 <= len(text) <= 1000:
        return f"build log must be 1..1000 characters, got {len(text)}"
    if "PLACEHOLDER" in text or "http://" in text or "https://" in text:
        return "build log still holds a placeholder or a link"
    if any(ord(ch) < 32 and ch not in "\n\t" for ch in text):
        return "build log holds control characters"
    stamps = re.findall(r"^Day ([123]), [A-Z]+", text, re.MULTILINE)
    if not stamps:
        return "build log carries no stamped day"
    if stamps != [str(day) for day in range(1, len(stamps) + 1)]:
        return f"stamped days out of order: {stamps}"
    if len(stamps) < 2:
        return "build log is still day 1 only; refresh it after day 2"
    return ""


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "build.txt"), encoding="utf-8") as fh:
        text = fh.read().strip()
    problem = check(text)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
