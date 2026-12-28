"""Monday Ate My Alarm: Your Funniest One-Line Excuse - make.fun entry."""
import os
from pathlib import Path

LINE = "Monday ate my alarm, hid my keys in yesterday's coat, and left me negotiating with a bus driver in one shoe - I am coming, just dramatically."
LIMIT = 160


def main():
    assert "\n" not in LINE, "entry must stay on one line"
    assert len(LINE) <= LIMIT, f"{len(LINE)} chars exceeds limit {LIMIT}"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
