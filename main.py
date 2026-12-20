#!/usr/bin/env python3
"""Fastest run-length encoder: aaabbc -> a3b2c1.

Reads one line of lowercase ASCII letters from stdin, writes the
encoding to stdout. Tight bytes loop, counts always printed.
"""
import sys


def main():
    data = sys.stdin.buffer.read().strip()
    if not data:
        return
    out = []
    prev = data[0]
    count = 1
    for byte in data[1:]:
        if byte == prev:
            count += 1
        else:
            out.append(bytes((prev,)) + str(count).encode())
            prev = byte
            count = 1
    out.append(bytes((prev,)) + str(count).encode())
    sys.stdout.buffer.write(b"".join(out) + b"\n")


if __name__ == "__main__":
    main()
