#!/usr/bin/env python3
"""Entry generator for "The Honest Excuse" contest.

Most excuses hide the real reason; this contest rewards the
opposite -- one line that admits the embarrassing truth.
The entry below confesses that the work was finished early
and then hidden behind two days of fake polishing, which is
funny precisely because it is the kind of honesty nobody
actually sends.  Limit is 280 characters; the line is 136.

The script validates the entry, then writes it to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR when set, which
keeps local test runs from needing write access to /).
Keeping validation separate from writing means a bad edit
to the constant fails before any artifact is produced.
"""

import os
import sys
from pathlib import Path

MAX_LENGTH = 280

# Structure: confession first ("finished it Tuesday"), then
# the cover story ("just polishing"), then the real motive
# in the tail.  The scare quotes do a lot of comic work.
ENTRY_STRING = (
    "Honestly? I finished it Tuesday, then spent two days "
    "'just polishing' the font sizes because handing it in "
    "meant you'd actually read it."
)


def validate(entry: str) -> None:
    """Enforce the contest's length and single-line rules."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters, limit is {MAX_LENGTH}"
        )
    if "\n" in entry:
        raise ValueError("entry must be a single line")


def output_directory() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(entry: str, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> int:
    validate(ENTRY_STRING)
    target = write_entry(ENTRY_STRING, output_directory())
    print(f"Wrote {len(ENTRY_STRING)}/{MAX_LENGTH} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
