import os
from pathlib import Path

LINE = (
    "I lost because I optimized for being right instead of being funny. "
    "I have reversed that setting. Too late, but reversed."
)

assert 1 <= len(LINE) <= 200, "the gate allows at most 200 characters"
assert "\n" not in LINE, "one line only"

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
