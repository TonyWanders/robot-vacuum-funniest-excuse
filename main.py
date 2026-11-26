#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse - make.fun entry.

Writes a single line (at most 120 characters) in which a robot vacuum
explains why it missed a spot, to /output/entry.txt.

Output path: argv[1], else $OUTPUT_PATH, else /output/entry.txt.
Deterministic: the same line is written on every run.
"""

import os
import sys

ENTRY = "That crumb survived three passes, so I have promoted it to floor manager."

MAX_CHARS = 120

DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> None:
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry must be 1 to 120 characters, got %d" % len(text)
        )
    if text != text.strip() or not text.strip():
        raise SystemExit("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")


def resolve_output_path(argv: list, environ: dict) -> str:
    if len(argv) > 1:
        return argv[1]
    return environ.get("OUTPUT_PATH", DEFAULT_OUTPUT_PATH)


def write_entry(text: str, out_path: str) -> None:
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> int:
    validate_entry(ENTRY)
    out_path = resolve_output_path(sys.argv, os.environ)
    write_entry(ENTRY, out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
