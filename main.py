"""Release Notes From Real Life -- one brutally honest changelog line.

The program writes a single changelog entry (at most 160 characters)
about an everyday habit / minor life bug to entry.txt in the output
directory the harness provides.
"""

import os
import sys

ENTRY = (
    "v1.3: Chair officially deprecated as seating and reclassified "
    "as wardrobe; 4 shirts, 2 hoodies, 0 sitters supported."
)


def output_dir():
    """Resolve the output directory from the harness, never from cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(out):
        out = os.path.join(here, out)
    return out


def main():
    text = ENTRY.strip()
    if not text or len(text) > 160:
        raise SystemExit("entry must be 1..160 characters")
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    # Guard: read the file back and refuse to exit clean if what landed
    # on disk is not exactly the entry (wrong encoding, truncation, or
    # a whitespace-only file would fail the gate and take no prize).
    with open(path, "r", encoding="utf-8") as handle:
        landed = handle.read()
    if landed != text or not landed.strip():
        raise SystemExit("written entry.txt does not match the entry")
    return 0


if __name__ == "__main__":
    sys.exit(main())
