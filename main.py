"""Sum the squares of the even integers in the single input line.

The grader places one ``<id>.in`` file under ``/input`` and expects the
answer in ``/output/<id>.out``.  Integers may have up to 1,000 digits and
there may be 500,000 of them, so parity is read from each token's final
digit byte before any conversion: odd tokens (about half of a large
input, including the very long ones) never pay for a big-integer parse.
Even tokens go through Python's exact ``int`` so squares and the total
stay precise far beyond float or 64-bit range.
"""

import os
import sys

# Byte values of the even decimal digits: 0, 2, 4, 6, 8.
EVEN_LAST_BYTES = frozenset((48, 50, 52, 54, 56))


def even_square_sum(data: bytes) -> int:
    """Return the sum of squares of the even integers in ``data``.

    ``data`` is one line of whitespace-separated decimal integers, each
    with an optional minus sign.  A token is even exactly when its last
    digit is even, which also covers zero and negative evens.  Repeated
    tokens reuse a cached square, since some inputs repeat a small set
    of values thousands of times.
    """
    total = 0
    square_cache: dict[bytes, int] = {}
    for token in data.split():
        if token[-1] not in EVEN_LAST_BYTES:
            continue
        cached = square_cache.get(token)
        if cached is None:
            value = int(token)
            cached = value * value
            square_cache[token] = cached
        total += cached
    return total


def locate_input() -> tuple[bytes, str | None]:
    """Read the grader's input file, returning its bytes and stem.

    The stem is ``None`` when there is no ``/input`` directory, in which
    case standard input is read instead so the program can also be run
    by hand in a terminal.
    """
    input_dir = "/input"
    if os.path.isdir(input_dir):
        names = sorted(name for name in os.listdir(input_dir)
                       if name.endswith(".in"))
        if names:
            chosen = names[0]
            with open(os.path.join(input_dir, chosen), "rb") as handle:
                return handle.read(), chosen[:-3]
    return sys.stdin.buffer.read(), None


def main() -> int:
    data, stem = locate_input()
    answer = str(even_square_sum(data)) + "\n"
    if stem is None:
        sys.stdout.write(answer)
        return 0
    os.makedirs("/output", exist_ok=True)
    output_path = os.path.join("/output", stem + ".out")
    with open(output_path, "w", encoding="ascii", newline="\n") as handle:
        handle.write(answer)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
