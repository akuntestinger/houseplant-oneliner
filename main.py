#!/usr/bin/env python3
"""Write the houseplant's passive-aggressive note to /output/entry.txt.

Entry for make.fun bounty "The Houseplant's Long Memory"
(u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47).

Standard library only. No network access. The output is deterministic:
the same single line, with no trailing newline, on every run.
"""

from pathlib import Path

ENTRY = "Just a gentle reminder: my lowest leaf turned yellow on Tuesday, and nobody said goodbye."

OUTPUT_PATH = Path("/output/entry.txt")

# The bounty gate: exactly one line, 1-200 characters, valid UTF-8.
MAX_CHARS = 200


def check_entry(entry: str) -> None:
    """Fail loudly instead of writing an entry the gate would reject."""
    if not entry or entry != entry.strip() or "\n" in entry:
        raise ValueError("entry must be exactly one non-empty line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters, over the 200 limit")
    entry.encode("utf-8")


def verify_output() -> None:
    """Re-read the written file and confirm it holds exactly the entry."""
    written = OUTPUT_PATH.read_bytes()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("verification failed: /output/entry.txt differs from ENTRY")


def main() -> int:
    check_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    verify_output()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
