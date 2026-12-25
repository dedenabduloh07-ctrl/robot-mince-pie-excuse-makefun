"""Calorie Protection Program - entry program.

Writes one judged text artifact. Revised after a first draft test: tightened for punch and clarity.
Whitespace is normalised to a single line, and the gate assert fails
loudly instead of shipping an over-long line.
"""
import os
from pathlib import Path

LINE = "I ate the last mince pie to protect you from its 400 calories. You're welcome. Also, it was delicious. Merry Christmas."
LIMIT = 160


def main() -> None:
    text = " ".join(LINE.split())
    assert "\n" not in text, "entry must stay on one line"
    assert 1 <= len(text) <= LIMIT, f"line is {len(text)} chars, limit {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
