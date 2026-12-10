"""One line for the last percent."""

import os
from pathlib import Path

# The whole contest in one breath: a charger treated like
# defibrillator paddles, and a phone begged to stay alive.
LINE = (
    "At 1%, I held the charger like defibrillator paddles "
    "and whispered, 'Clear — stay with me, you beautiful rectangle.'"
)


assert 1 <= len(LINE) <= 140, "the last percent allows one tight line"


def emit() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
