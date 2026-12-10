#!/usr/bin/env python3
"""Session-expired entry: write the one-line notice to the output file.

Standard library only. Reads entry.txt next to this script, validates it
against the bounty gate (UTF-8 text, exactly one line, 1-199 characters,
not only white space, no control characters), then copies it unchanged to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

The output is byte-for-byte identical to entry.txt, including its single
trailing newline, so the gate counts exactly the line the author wrote.
"""

import os
import shutil
import sys
from pathlib import Path

MAX_CHARS = 199


def fail(message: str) -> "NoReturn":
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    repo_dir = Path(__file__).resolve().parent
    source = repo_dir / "entry.txt"

    try:
        raw = source.read_bytes()
    except OSError as exc:
        fail(f"cannot read {source}: {exc}")

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail(f"entry.txt is not valid UTF-8 ({exc}); the gate requires UTF-8 text")

    # Exactly one line: a single trailing newline is the file's line
    # terminator, anything else that breaks the line is a second line.
    line = text[:-1] if text.endswith("\n") else text
    if "\n" in line or "\r" in line:
        fail("entry.txt must be exactly one line: it contains an internal line break")

    bad_controls = sorted({ch for ch in line if ord(ch) < 0x20 or ord(ch) == 0x7F})
    if bad_controls:
        fail(
            "entry.txt contains control characters "
            + ", ".join(f"U+{ord(ch):04X}" for ch in bad_controls)
            + "; the entry must be plain printable text"
        )

    if not line.strip():
        fail("entry.txt is empty or only white space; the gate requires 1-199 characters")

    if len(line) > MAX_CHARS:
        fail(
            f"entry.txt is {len(line)} characters, {len(line) - MAX_CHARS} over "
            f"the {MAX_CHARS}-character limit"
        )

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        resolved_out = output_dir.resolve()
    except OSError:
        resolved_out = output_dir.absolute()
    if resolved_out == repo_dir or repo_dir in resolved_out.parents:
        fail(
            f"refusing to write into the repository: MAKEFUN_OUTPUT_DIR={output_dir} "
            "resolves inside the repo; the output must go to a separate directory"
        )

    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, output_dir / "entry.txt")
    except OSError as exc:
        fail(f"cannot write output to {output_dir}: {exc}")


if __name__ == "__main__":
    main()
