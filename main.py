"""The excuse you blurt out after wiping production.

Writes one line -- the excuse a developer gives in the first second after
deleting the production database -- to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python 3.13 standard library only.
"""

import os
from pathlib import Path

LINE = "Don't worry, it's all in git. Well \u2014 the code is. The data was never in git."

MAX_CHARS = 140


def check_line(line: str) -> str:
    """Enforce the gate: 1-140 chars, one line, not only whitespace."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry must not be empty")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} chars, over the 140 limit")
    return stripped


def build_entry() -> str:
    """Return the single-line excuse, enforcing the gate."""
    return check_line(LINE)


def main() -> None:
    entry = build_entry()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # No trailing newline: the gate counts characters, so write exactly the line.
    out_path.write_text(entry, encoding="utf-8")
    print(f"wrote {out_path} ({len(entry)} chars)")


if __name__ == "__main__":
    main()
