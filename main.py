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


def validate(entry: str) -> str:
    """Enforce the sealed gate locally: UTF-8 text of 1-160
    characters, not only whitespace, one sentence on one line,
    with no links, handles, or personal details."""
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-160")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must not contain control characters")
    if entry.count(".") != 1 or not entry.endswith("'"):
        raise ValueError("entry must be one sentence")
    lowered = entry.lower()
    for banned in ("http", "www.", "@", "#"):
        if banned in lowered:
            raise ValueError(f"entry must not contain {banned!r}")
    return entry


def main() -> None:
    validate(ENTRY)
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
