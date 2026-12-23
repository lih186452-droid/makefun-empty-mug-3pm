"""Write the empty mug's 3 PM text as UTF-8 without a trailing newline."""

from pathlib import Path

MESSAGE = "3 PM. Dana, please refill me. You've been fake sipping through this entire Zoom call. I'm glass."
assert len(MESSAGE) <= 160
assert MESSAGE.splitlines() == [MESSAGE]


if __name__ == "__main__":
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(MESSAGE, encoding="utf-8")
