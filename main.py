#!/usr/bin/env python3
"""Write the one-line doomsday prediction entry."""

from pathlib import Path

LINE = (
    "April 1, 2027: the world ends when every 'urgent' meeting could "
    "have been an email, and the calendar finally takes revenge."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
