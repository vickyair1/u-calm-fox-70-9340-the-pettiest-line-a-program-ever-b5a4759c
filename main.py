"""The Pettiest Line a Program Ever Delivered — push entry.

Writes one line to entry.txt under MAKEFUN_OUTPUT_DIR (default /output):
eleven minutes of a typing indicator, spent delivering two letters.
"""

import os
import sys

WAIT_MINUTES = 11
INDICATOR = "typing..."
PAYOFF = "ok"

_NUMBER_WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}


def compose() -> str:
    # The program measures its own grievance: the wait is stated in
    # minutes, the payoff in letters, and the ratio is the joke.
    letters = _NUMBER_WORDS[len(PAYOFF)]
    return (
        f"It spent {WAIT_MINUTES} minutes '{INDICATOR}' "
        f"to deliver a {letters}-letter '{PAYOFF}'."
    )


def validate(line: str) -> None:
    if not 1 <= len(line) <= 140:
        raise ValueError(f"length {len(line)} outside 1..140")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("leading or trailing whitespace")
    if "  " in line:
        raise ValueError("double space wastes bytes on the tie-break")
    if not line.strip():
        raise ValueError("line is only whitespace")
    line.encode("utf-8").decode("utf-8")


def main() -> int:
    line = compose()
    validate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = line.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    with open(path, "rb") as fh:
        on_disk = fh.read()
    if on_disk != payload:
        raise ValueError("entry.txt on disk does not match the composed line")
    if os.stat(path).st_mode & 0o777 != 0o644:
        raise ValueError("entry.txt mode is not 0644")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
