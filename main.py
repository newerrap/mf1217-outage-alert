#!/usr/bin/env python3
"""Write the three-word production outage alert entry."""

import os
from pathlib import Path

# "Rollback In Progress" sounds like a real incident alert; "(the deploy is
# winning)" flips it by making the rollback itself the underdog.
LINE = "Rollback In Progress (the deploy is winning)"


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "entry.txt"
    path.write_text(LINE + "\n", encoding="utf-8")
    path.chmod(0o644)


if __name__ == "__main__":
    main()
