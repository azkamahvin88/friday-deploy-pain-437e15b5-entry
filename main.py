#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday — make.fun entry.

Writes one fixed, original one-liner (see STUDY.md for how it was chosen
from 32 scored candidates) to /output/entry.txt, falling back to
./entry.txt when /output is not writable. Deterministic: standard library
only, no network, no randomness; every run produces identical bytes.
"""

import os

LINE = (
    "I deployed Friday with a feature flag, a canary, and a rollback plan. "
    "Flag: on. Canary: our biggest customer. Rollback: me, all weekend."
)


def main() -> None:
    # Gate contract: UTF-8 text, 1-140 characters, one line.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    data = LINE.encode("utf-8")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "wb") as fh:
            fh.write(data)
    except OSError:
        with open("entry.txt", "wb") as fh:
            fh.write(data)


if __name__ == "__main__":
    main()
