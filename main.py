"""Breakfast, upgraded with one jar and one spoon.

The trick is contrast: hot chili crisp against cold garlicky
yogurt, a crisp-edged egg on toast, lemon zest over the top.
"""

import os
from pathlib import Path

LINE = (
    "Fry the egg in chili crisp, slide it onto garlicky yogurt "
    "toast, and finish with lemon zest: creamy, crunchy, bright, "
    "and suddenly restaurant food."
)
CAP = 180


def serve() -> Path:
    if len(LINE) >= CAP:
        raise ValueError(f"line is {len(LINE)} chars, cap is under {CAP}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    plate = out / "entry.txt"
    plate.write_text(LINE + "\n", encoding="utf-8")
    assert plate.read_text(encoding="utf-8").strip() == LINE
    assert "#" not in LINE and "http" not in LINE
    return plate


if __name__ == "__main__":
    print("plated:", serve().name, len(LINE), "chars")
