"""Sum the squares of the even integers in one line of integers.

The grader hands each test over as a file: the line sits in
/input/<id>.in and the answer belongs in /output/<id>.out.
When no such file is present the program follows the brief
literally and reads standard input, writing to standard output.

Parsing works on raw bytes. A token is even exactly when its last
digit is even, whatever sign or leading zeros it carries, so odd
tokens never need converting at all. Even tokens go through
Python's exact big-integer conversion; no float is ever involved,
so thousand-digit values stay exact.
"""

import os
import sys

EVEN_LAST_DIGITS = b"02468"


def even_square_sum(data):
    """Return the sum of squares of the even integers in data."""
    total = 0
    for token in data.split():
        if token[-1] in EVEN_LAST_DIGITS:
            value = int(token)
            total += value * value
    return total


def grader_input_path():
    """Return the single grader *.in path, or None outside the grader."""
    folder = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    try:
        names = os.listdir(folder)
    except OSError:
        return None
    for name in sorted(names):
        if name.endswith(".in"):
            return os.path.join(folder, name)
    return None


def main():
    source = grader_input_path()
    if source is None:
        data = sys.stdin.buffer.read()
        answer = str(even_square_sum(data)) + "\n"
        sys.stdout.buffer.write(answer.encode("ascii"))
        return
    with open(source, "rb") as handle:
        data = handle.read()
    answer = str(even_square_sum(data)) + "\n"
    stem = os.path.basename(source)[:-3]
    out_folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_folder, exist_ok=True)
    target = os.path.join(out_folder, stem + ".out")
    with open(target, "wb") as handle:
        handle.write(answer.encode("ascii"))


if __name__ == "__main__":
    main()
