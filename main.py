"""One Line: Your Wi-Fi Router Finally Confesses.

The router's first words, written to /output/entry.txt: it does not
crash at the worst moment every night, it clocks out — dying is the
only leave request its owner ever approves.
"""

import os
import sys

LINE = (
    "I die during the finale because I've streamed 4,000 hours of your "
    "'one last episode' without a day off, and unplugging me is the only "
    "PTO request you ever approve."
)

MAX_CHARS = 280


def check(line: str) -> str:
    """Hold the confession to the gate: one line, 1-280 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("confession must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"confession is {len(line)} chars, limit {MAX_CHARS}")
    if not line.strip():
        raise ValueError("confession is blank")
    return line


def write_entry(line: str, out_dir: str = "/output") -> str:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return path


def main(argv: list[str]) -> int:
    line = check(LINE)
    out_dir = argv[1] if len(argv) > 1 else "/output"
    path = write_entry(line, out_dir)
    print(f"{line}  [{len(line)} chars -> {path}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
