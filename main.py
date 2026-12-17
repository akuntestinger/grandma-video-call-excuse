#!/usr/bin/env python3
"""Write the one-line late-to-work excuse to entry.txt.

Deterministic, Python standard library only. The line goes to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, otherwise
/output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — my grandma video-called at 8:12 to ask why I wasn't "
    "answering her video call, and explaining took longer than the call."
)


def main() -> None:
    # Gate guard: the bounty accepts 1-140 characters; this line is 136.
    assert 1 <= len(LINE) <= 140, len(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
