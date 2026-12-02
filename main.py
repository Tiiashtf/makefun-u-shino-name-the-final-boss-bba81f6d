#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry.

Writes one original final-boss name, and nothing else, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The name: "The Unmade King" — three words. A king who was unmade, and
who unmakes everything he touches: the paradox is the threat. Short,
heavy when said aloud, and easy to repeat days later.
"""

import os
import shutil
import sys

BOSS_NAME = "The Unmade King"


def _clear_output_dir(path):
    """Remove only the CONTENTS of the output dir, never the dir itself.

    The grader may run with a root-owned output dir inside a sticky
    parent; deleting the dir itself would fail with EPERM.
    """
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or os.path.isfile(target):
            os.unlink(target)
        elif os.path.isdir(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    _clear_output_dir(out_dir)
    entry_path = os.path.join(out_dir, "entry.txt")
    data = BOSS_NAME.encode("utf-8")
    with open(entry_path, "wb") as fh:
        fh.write(data)
    # Read it back and verify byte for byte: UTF-8, 1-60 chars, not blank.
    with open(entry_path, "rb") as fh:
        back = fh.read()
    if back != data:
        print("read-back mismatch", file=sys.stderr)
        return 1
    text = back.decode("utf-8")
    if not 1 <= len(text) <= 60 or not text.strip():
        print("gate check failed", file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
