#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send — make.fun entry.

Writes the single line to /output/entry.txt (falling back to ./out/entry.txt
when /output is not writable, e.g. a local test run).
"""

import os
import sys

# The line: the deleted draft, naming the exact moment — the deck forwarded
# upstairs with one name quietly removed, and the meeting that renamed it
# "our" work.
LINE = (
    "Per my last email — the deck you forwarded to leadership with only "
    "your name on it — consider this my resignation, backdated to the "
    "meeting where you called it 'our' work."
)


def output_path() -> str:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local_dir = os.path.join(os.getcwd(), "out")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def check_gate(line: str) -> None:
    """Mirror the sealed gate: UTF-8 text, 1-200 characters, not only
    white space, and exactly one line."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-200")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    check_gate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
