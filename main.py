#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — make.fun entry.

Writes one line (1-140 characters) naming the pettiest thing a piece of
software has ever done to a person, to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output), and prints it to stdout.

Deterministic, standard library only, no network.
"""

import os
import sys


def build_line() -> str:
    """Compose the entry line.

    The grievance: a phone autocorrects a resignation into its exact
    opposite with a single hyphen, then CCs the boss — the smallest
    possible edit with the largest possible consequence.
    """
    actor = "My phone"
    # "helpfully" carries the betrayal: the program meant well, which is
    # exactly what makes the edit petty rather than merely broken.
    manner = "helpfully"
    verb = "autocorrected"
    # The whole grievance is one inserted hyphen: "resign" (quit) becomes
    # "re-sign" (sign again). Build the flipped form by inserting that
    # hyphen, so the code performs the same one-character betrayal.
    quit_word = "resign"
    flipped_word = quit_word[:2] + "-" + quit_word[2:]
    before = f'"I {quit_word}"'
    after = f'"I {flipped_word}"'
    sting = "and CC'd my boss"
    return f"{actor} {manner} {verb} {before} to {after} {sting}."


def validate(line: str) -> None:
    """Validate the line against the bounty gate before writing.

    Raises ValueError on any violation.
    """
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    # UTF-8 round-trip: the file must be valid UTF-8 text.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line does not survive a UTF-8 round-trip")
    if not (1 <= len(line) <= 140):
        raise ValueError(f"line must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def main() -> int:
    line = build_line()
    validate(line)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    # No trailing newline: the file holds exactly the line.
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)

    # Read back and confirm the bytes on disk are exactly the line.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != line:
        raise ValueError("entry.txt content does not match the line")

    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
