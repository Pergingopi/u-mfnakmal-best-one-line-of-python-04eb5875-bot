#!/usr/bin/env python3
"""Best One Line of Python — a card-number check in one expression.

The submitted line runs the Luhn checksum over the test number
4532015112830366: every second digit from the right is doubled, the
digits of each product are added up, and the total is tested against
ten. What is usually written as a loop with a running total becomes
one nested generator expression, and it prints True for that valid
number and False when the last digit is changed to 7.

This file is the entry program. It assembles the line, checks it
against the sealed gate (1 to 500 characters of UTF-8 text, not only
white space), and writes it to ``entry.txt`` inside the output
directory it is given (``/output`` when no argument is passed). The
run is deterministic — identical bytes every time — and it touches no
network, no clock and no random source.
"""

import os
import sys

# Sealed gate: the entry must be 1 to 500 characters long.
GATE_MIN = 1
GATE_MAX = 500

# Where the entry goes when the caller passes no directory.
DEFAULT_OUT_DIR = "/output"

# The file the judge reads.
ENTRY_FILE = "entry.txt"

# The two halves of the entry line. Joined, they read:
#   print(sum(sum(map(int,str(int(d)*(2 if i%2 else 1))))
#   for i,d in enumerate(str(4532015112830366)[::-1]))%10==0)
_LINE_OPEN = "print(sum(sum(map(int,str(int(d)*(2 if i%2 else 1))))"
_LINE_CLOSE = "for i,d in enumerate(str(4532015112830366)[::-1]))%10==0)"


def build_line():
    """Assemble the entry line from its two stored halves."""
    return _LINE_OPEN + _LINE_CLOSE


def _check_line(line):
    """Reject anything the sealed gate would refuse."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not GATE_MIN <= len(line) <= GATE_MAX:
        raise ValueError("entry must be 1 to 500 characters")
    if not line.strip():
        raise ValueError("entry must not be only white space")


def _empty_out_dir(path):
    """Remove every entry inside the output directory, keep the dir."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            for root, dirs, files in os.walk(target, topdown=False):
                for f in files:
                    os.unlink(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(target)
        else:
            os.unlink(target)


def _write_text(path, text):
    """Write text bytes to path with mode 0644, readable by the grader."""
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, text.encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(path, 0o644)


def run(argv):
    """Build, gate and publish the entry line."""
    out_dir = argv[1] if len(argv) > 1 else DEFAULT_OUT_DIR
    line = build_line()
    _check_line(line)
    _empty_out_dir(out_dir)
    _write_text(os.path.join(out_dir, ENTRY_FILE), line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv))
