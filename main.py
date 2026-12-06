#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Excuse You Blurt Out After Wiping Production".

Writes one original spoken line -- the excuse a developer blurts out in the
first second after deleting the production database -- to entry.txt under
MAKEFUN_OUTPUT_DIR (default /output), after validating it against the gate:
UTF-8 text of 1 to 140 characters, a single line, not only whitespace, with
no leading or trailing whitespace and no control characters.
"""

import os
import sys
import unicodedata

LINE = (
    "I typed BEGIN first, ran the DROP, then typed COMMIT because my "
    "fingers just do that now. Prod is gone. My fingers are fine."
)


def validate(line: str) -> None:
    """Raise ValueError unless line satisfies every gate condition."""
    encoded = line.encode("utf-8")
    if encoded.decode("utf-8") != line:
        raise ValueError("line does not round-trip as UTF-8")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-140")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line with no newline characters")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    for char in line:
        if unicodedata.category(char) == "Cc":
            raise ValueError(f"line contains control character U+{ord(char):04X}")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    payload = LINE.encode("utf-8")
    fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        view = memoryview(payload)
        while view:
            written = os.write(fd, view)
            view = view[written:]
        os.fsync(fd)
    finally:
        os.close(fd)
    os.chmod(out_path, 0o644)
    dir_fd = os.open(out_dir, os.O_RDONLY)
    try:
        os.fsync(dir_fd)
    finally:
        os.close(dir_fd)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
