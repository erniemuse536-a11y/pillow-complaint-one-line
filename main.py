"""Your Pillow's Funniest One-Line Complaint About You (make.fun entry).

Writes the pillow's one-sentence complaint to /output/entry.txt, the
file the sealed scorer reads, and echoes it to stdout. Standard
library only, offline, deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "After years of being punched into shape, drooled through, and "
    "dropped on the floor, you call one hotel pillow 'support.'"
)


def main() -> None:
    os.umask(0o022)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(ENTRY + "\n", encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        # Local run outside the grader: still show the entry.
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
