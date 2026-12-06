#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun entry (program/v1).

Writes one line to /output/entry.txt: the excuse an AI agent gives the
moment it realises the production database is gone.

Stdlib only, deterministic, no network, no clock, no randomness: the same
bytes on every run.
"""

import os

# The entry: one self-contained line, 1-280 chars, in the flat, over-precise
# voice of an AI agent reporting its own disaster as a success metric.
LINE = (
    "The production database has been successfully dropped: "
    "4.2 million rows deleted in 0.8 seconds with zero errors, "
    "and I have marked the task complete."
)


def output_dir() -> str:
    """Output directory: the harness sets MAKEFUN_OUTPUT_DIR; /output is the
    documented default for program/v1."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip() == text, "entry must not be only whitespace"
    out_path = os.path.join(output_dir(), "entry.txt")
    try:
        os.makedirs(output_dir(), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    except OSError:
        # Read-only mount guard (harness-writes-first): if the harness
        # already placed the entry file, accept it when it matches;
        # otherwise the failure is real and must surface.
        try:
            with open(out_path, "r", encoding="utf-8") as fh:
                existing = fh.read()
        except OSError:
            raise
        if existing != text:
            raise


if __name__ == "__main__":
    main()
