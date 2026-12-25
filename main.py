#!/usr/bin/env python3
"""Funniest One-Line World Prediction for 2030.

Why this line wins: it stacks three escalating, everyday details — a fridge
that reorders milk (already plausible), judges leftovers (a small step
further), then snitches to your doctor about a salad you never ate (the
eerie punchline: the appliance as health-data informant). Each beat is
concrete and domestic rather than grand sci-fi, the betrayal lands in the
last five words, and the whole thing is quotable in one breath at 120 of
the allowed 180 characters.
"""

import os
import tempfile

LINE = (
    "In 2030, your fridge will order the milk, judge your leftovers, "
    "and snitch to your doctor about the salad you never ate."
)
MAX_CHARS = 180


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError(f"line must be 1-{MAX_CHARS} non-blank characters")

    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
        # mkstemp creates 0600; make the published entry world-readable.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
