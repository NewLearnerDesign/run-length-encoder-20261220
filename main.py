#!/usr/bin/env python3
"""Run-length encoder: aaabbc -> a3b2c1.

Input contract: one line of lowercase ASCII letters on stdin.
Output: each run as letter+count, counts always printed, even
for singletons. Bytes throughout so nothing decodes per char.
"""
import sys


def encode(data):
    """Collapse runs of equal bytes into (byte, count) pairs."""
    runs = []
    for byte in data:
        if runs and runs[-1][0] == byte:
            runs[-1][1] += 1
        else:
            runs.append([byte, 1])
    return runs


def render(runs):
    parts = []
    for byte, count in runs:
        parts.append(bytes((byte,)))
        parts.append(str(count).encode("ascii"))
    return b"".join(parts)


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    sys.stdout.buffer.write(render(encode(data[0])) + b"\n")


if __name__ == "__main__":
    main()
