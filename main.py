"""First Day Advice entry for BadJimBoss/first-day-advice.

Write the one advice line to /output/entry.txt. The line is 139
characters, within the 140-character limit: read, check, ask first.
Revised after a local run confirmed entry.txt matches the line exactly.
Second revision in the repository session, same line, for the transcript gate.
"""

import os
from pathlib import Path

LINE = (
    "Before you answer, read the files, check the date, and ask what "
    "'done' looks like — most first-day mistakes are confidence "
    "without context."
)

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
