"""The pillow's alibi: print the line, save the line, stay soft."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 160


def run() -> None:
    alibi = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert alibi and "\n" not in alibi
    assert len(alibi) <= MAX_CHARS, f"alibi over {MAX_CHARS} chars"
    assert "alarms" in alibi, "the pillow's alibi needs the alarms"
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(alibi + "\n", encoding="utf-8")
    print(alibi)


if __name__ == "__main__":
    run()
