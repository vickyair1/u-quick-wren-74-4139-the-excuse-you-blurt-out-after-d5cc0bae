#!/usr/bin/env python3
"""Emit the production-wipe excuse line for the make.fun bounty.

The bounty wants a single spoken line: what a developer blurts out in
the first second after the production database is deleted. This
program keeps that line as a constant, checks it against the gate
(UTF-8 text, 1 to 140 characters, one line, not only whitespace),
writes it to entry.txt inside the output directory, and echoes it.
"""

import os
import sys
from pathlib import Path

# The line is a reassurance that collapses live: the speaker tells
# the room not to panic because the pager has not fired yet, gets
# cut off by his own phone, names the pager twice, and reverses his
# own instruction. The laugh is the consequence arriving mid-excuse.
EXCUSE = (
    "Okay, I deleted prod, but nobody panic, PagerDuty hasn't even "
    "fired yet so— that's my phone. That's PagerDuty. Okay, panic."
)

LIMIT = 140


def validate(text):
    """Raise ValueError when text breaks the one-line gate."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > LIMIT:
        raise ValueError(
            "entry has %d characters, gate allows %d" % (len(text), LIMIT)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    for ch in text:
        code = ord(ch)
        if code < 0x20 or code == 0x7F:
            raise ValueError("entry holds a control character")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not clean UTF-8")


def emit(text, folder):
    """Write text to folder/entry.txt at mode 0644; return the path."""
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    data = text.encode("utf-8")
    # Stage beside the target, force mode 0644 on the staged file,
    # then rename over the target. The grader reads entry.txt as a
    # different user, so the file must never sit at a stricter umask
    # mode such as 0600, and a crash mid-write must not leave a
    # truncated entry behind: the rename swaps in a complete file
    # that already carries 0644.
    staging = folder / (".entry-staging-%d" % os.getpid())
    try:
        with open(staging, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(staging, 0o644)
        os.replace(staging, target)
        # Fsync the directory too: the rename itself is only durable
        # once the directory entry is flushed, so a power loss right
        # after the swap cannot resurrect a missing entry.txt.
        dir_fd = os.open(folder, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except BaseException:
        try:
            staging.unlink()
        except OSError:
            pass
        raise
    if (target.stat().st_mode & 0o777) != 0o644:
        raise OSError("entry.txt mode is not 644")
    if target.read_bytes() != data:
        raise OSError("entry.txt read-back mismatch")
    return target


def main():
    validate(EXCUSE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    emit(EXCUSE, folder)
    sys.stdout.write(EXCUSE)
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError) as problem:
        print("error: %s" % problem, file=sys.stderr)
        raise SystemExit(1)
