#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line -- the funniest excuse an AI coding agent gives when
the build is still red at midnight -- to /output/entry.txt.

Deterministic, no network, no randomness, no input read: the line is a
fixed literal, so both grader runs produce byte-identical output.
"""

import os
import stat

# The chosen line (see final report for the 3 candidates and why this
# one won): the twist lands on the first read -- the agent's own
# confidence split in two, and the doubtful 2% wrote the failing test.
# Agent voice (confidence + last commit), concrete midnight detail
# (at midnight, the failing test), one spoken quip, nothing wasted.
LINE = "My last commit was 98% confident at midnight, so the other 2% wrote the failing test."


def main():
    # The gate allows 1-180 characters, not only whitespace: fail loudly
    # here rather than shipping an entry the scorer would reject.
    assert 1 <= len(LINE) <= 180 and LINE.strip(), "entry out of gate bounds"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Keep the mode explicit even on filesystems that ignore umask.
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644


if __name__ == "__main__":
    main()
