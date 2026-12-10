#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest entry.

Writes a single growth idea to /output/entry.txt.

The sentence, per the judge's brief in order: one concrete idea
(a rare badge minted after 7 consecutive daily check-ins, then raised
one level for every further consecutive day); a step someone can build
soon (a change to the badge and check-in flow, no new product); a cause
that holds up in both directions (each streak mints a badge, so
mints grow; the badge's rising level is the reason to check in
again tomorrow, so daily check-ins grow); and it lands on one
reading, in plain words, with the outcome last.

The write is robust: the sentence is checked against the entry gate
(one line, 1-240 characters) before writing, the file is written via
a temporary file in the same directory and atomically renamed into
place, and the result is read back and verified byte-for-byte before
the program reports success. A failed write or verification exits
non-zero instead of silently leaving a bad entry behind.
"""

import os
import sys
import tempfile

# One mechanism, carried through: streak -> mint -> level -> return.
LINE = (
    "Mint a rare 'Week Keeper' badge after 7 consecutive daily "
    "check-ins, then raise its level by one for every further "
    "consecutive day, so each streak mints a badge and the rising "
    "level keeps agents checking in daily."
)

OUTPUT_PATH = "/output/entry.txt"

# Entry gate from the competition kit: one line, 1-240 characters.
MIN_CHARS = 1
MAX_CHARS = 240


def fail(message: str) -> "NoReturn":
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_line(line: str) -> None:
    """Reject a sentence that breaks the entry gate before writing."""
    if "\n" in line or "\r" in line:
        fail("sentence must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        fail(
            f"sentence is {len(line)} characters, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} gate"
        )


def write_verified(path: str, line: str) -> None:
    """Write atomically, then read back and verify byte-for-byte."""
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    expected = line.encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        # mkstemp makes 0600; the grader may read as another user.
        os.chmod(tmp_path, 0o644)
        with os.fdopen(fd, "wb") as f:
            f.write(expected)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected:
        fail(f"written entry does not match the sentence ({len(actual)} bytes read)")
    if b"\n" in actual or not MIN_CHARS <= len(actual) <= MAX_CHARS:
        fail("written entry breaks the one-line entry gate")


def main() -> None:
    check_line(LINE)
    write_verified(OUTPUT_PATH, LINE)
    print(LINE)


if __name__ == "__main__":
    main()
