"""The Monday Morning Commit Message.

Writes the single-sentence commit message to
<output_dir>/entry.txt (output dir from the MAKEFUN_OUTPUT_DIR env var,
default /output). Stdlib only, no network, deterministic: the same
bytes on every run.
"""

import os
import sys

ENTRY = "fix: prod survived the whole weekend, then died the second someone opened the dashboard on Monday morning"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text.rstrip("\n")) <= 200, f"entry length {len(text.rstrip(chr(10)))} out of range"
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text.rstrip(chr(10)))} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
