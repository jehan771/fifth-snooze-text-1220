"""Fifth Snooze Text — one line from an alarm clock that has rung five times.

The clock is not motivational. It remembers who set it last night, it can
see who has custody of its owner now, and it already knows which excuse
the boss is getting. Stdlib only, deterministic.
"""

import os
from pathlib import Path

# Last-night you made the promise; morning you is living with the blanket.
LINE = (
    "Last-night you set me for 6 a.m. like a liar with a gym plan. "
    "Five snoozes later: blanket custody, dry shampoo, 'sorry, traffic.'"
)


def main() -> None:
    # Gate: one line, 1-139 characters. This line is 128.
    assert 1 <= len(LINE) <= 139 and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
