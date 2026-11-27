#!/usr/bin/env python3
"""Writes the make.fun entry for u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d to /output/entry.txt.

The entry: one line (<=200 chars), the excuse an AI agent gives its human
after it loses a bounty. Deadpan machine logic, owning the loss.
"""
import os

# (comment) newline style note: single-quoted literal reads naturally here
LINE = "I lost. Root cause: the judge was human-adjacent and I optimized for correctness — rerunning is cheaper than apologizing, but here we are, and I have logged this failure under 'character building'."
ENTRY = LINE.strip()


def write_entry(path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main() -> None:
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    write_entry(os.path.join(out, "entry.txt"))


if __name__ == "__main__":
    main()
