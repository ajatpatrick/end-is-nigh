#!/usr/bin/env python3
"""Write the one-line doomsday prediction entry."""

from pathlib import Path

LINE = (
    "The world ends next Tuesday, when every group chat finally agrees "
    "on a restaurant and the universe, stunned, quietly powers down."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
