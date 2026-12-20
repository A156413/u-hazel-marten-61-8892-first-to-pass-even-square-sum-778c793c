#!/usr/bin/env python3
"""Sum of squares of the even integers in a line of integers.

make.fun program/v1 harness contract: the grader places one case file
``<id>.in`` in the input directory (``MAKEFUN_INPUT_DIR``, default
``/input``) and expects the answer in ``<id>.out`` in the output
directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``).  When no input
file is present the program falls back to the brief's plain contract:
read integers from standard input and write the answer to standard
output.

Input is whitespace-separated decimal integers (one line in the graded
tests, but any whitespace layout is accepted).  Integers may be far
larger than 64 bits -- up to 1,000 digits -- so the arithmetic uses
Python's exact big integers throughout; no float is ever involved.
Odd integers (including negative odds) are ignored, negative evens
count with a positive square, and an input with no even integer (or
no integer at all) answers 0.

Speed: the whole input is read as bytes and split once.  Parity is
read from each token's last byte -- the ASCII codes of the digits
'0'..'9' have the same parity as the digits themselves -- so odd
tokens, however huge, never pay for an int() conversion.  Only even
tokens are converted and squared.
"""

import os
import sys

# Squares of many 1,000-digit evens can exceed Python's default
# int<->str digit cap (4,300) both when parsing and when printing the
# answer; lift it so a large-but-valid case cannot crash the program.
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def even_square_sum(data: bytes) -> int:
    """Return sum(x*x for even x in the integers written in *data*)."""
    total = 0
    for token in data.split():
        # Last byte is the final digit; its ASCII parity matches the
        # digit's parity, hence the integer's parity (sign aside).
        # Guard the digit range first: a stray non-numeric token (e.g.
        # punctuation) whose last byte happens to be even must be
        # skipped, not fed to int() where it would raise.
        if 48 <= token[-1] <= 57 and token[-1] & 1 == 0:
            try:
                value = int(token)
            except ValueError:
                continue
            total += value * value
    return total


def solve_file(in_path: str, out_path: str) -> None:
    with open(in_path, "rb") as handle:
        data = handle.read()
    answer = str(even_square_sum(data)) + "\n"
    with open(out_path, "w", encoding="ascii", newline="\n") as handle:
        handle.write(answer)


def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    try:
        names = sorted(os.listdir(input_dir))
    except OSError:
        names = []
    cases = [name for name in names if name.endswith(".in")]

    if cases:
        os.makedirs(output_dir, exist_ok=True)
        for name in cases:
            solve_file(
                os.path.join(input_dir, name),
                os.path.join(output_dir, name[: -len(".in")] + ".out"),
            )
        return 0

    # No case file: fall back to stdin -> stdout.
    data = sys.stdin.buffer.read()
    sys.stdout.write(str(even_square_sum(data)) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
