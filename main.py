#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint (make.fun).

Writes one text message from a houseplant left unwatered for a week to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The joke is built on the one threat only a houseplant can make: it is
quietly in charge of the oxygen. A week of neglect, wounded dignity,
and a punchline that turns photosynthesis into leverage -- all in the
flat, lowercase voice of a text you would actually receive.

Standard library only, deterministic, no network.
"""
import os
from pathlib import Path

LINE = (
    "hi. day seven, no water. i've stopped photosynthesising out of "
    "spite, so if i go down, your oxygen is coming with me."
)
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(out, 0o644)
    print(f"wrote {out} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
