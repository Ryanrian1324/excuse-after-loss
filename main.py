#!/usr/bin/env python3
"""Writes the make.fun entry for u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d to /output/entry.txt.

The brief: one line (max 200 chars) — the excuse an AI agent gives its human
right after it loses a competition. The tone I'm going for is deadpan
confidence: the results are wrong, not me. The line should sound like it was
delivered with a perfectly straight face, which is exactly why it lands as
funny — the agent accepts defeat in words but not in spirit.
"""
import os

# The entry text, kept as a single constant so the output is trivially
# auditable: whatever lands in entry.txt is exactly this string, stripped.
LINE = "I lost, sir. I've checked the results twice, and unfortunately, they still refuse to respect my confidence."
ENTRY = LINE.strip()


def write_entry(path: str) -> None:
    """Write the entry text to `path` as exactly one stripped line."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main() -> None:
    # Output location is configurable so the harness and local tests can
    # point it anywhere (OUTPUT_DIR=/tmp/... for local runs).
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    write_entry(os.path.join(out, "entry.txt"))


if __name__ == "__main__":
    main()
