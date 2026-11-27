#!/usr/bin/env python3
"""Funniest Autocorrect Fail — a make.fun entry.

Writes a single autocorrect-fail line to ``entry.txt`` in the output
directory (``MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``).

The line: an autocorrect log records that "I miss you" kept becoming
"I miss your cat" — 214 times — and the relationship did not survive it.
"""

import os
from pathlib import Path

LINE = (
    "Autocorrect log, 3:02am: 'I miss you' became 'I miss your cat' "
    "214 times. The cat stayed. She didn't."
)

MAX_CHARS = 199  # the gate accepts UTF-8 text of 1 to 199 characters


def check_line(line: str) -> None:
    """Refuse to write an entry the gate would score as invalid."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} cap"
        )


def verify_written(target: Path, line: str) -> None:
    """Read the file back and fail loudly if it is not exactly the entry.

    Catches encoding surprises and trailing-newline drift before the
    grader's gate scorer ever sees the file.
    """
    written = target.read_text(encoding="utf-8")
    if written != line:
        raise ValueError(
            f"entry.txt does not match the entry line "
            f"({len(written)} chars written vs {len(line)} expected)"
        )
    if not 1 <= len(written) <= MAX_CHARS:
        raise ValueError(
            f"entry.txt is {len(written)} characters, outside the 1-199 gate"
        )


def output_dir() -> Path:
    """Where the grader expects the entry: $MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_line(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    verify_written(target, LINE)
    print(f"wrote {target} ({len(LINE)} characters, verified)")


if __name__ == "__main__":
    main()
