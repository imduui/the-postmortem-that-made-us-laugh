#!/usr/bin/env python3
"""Entry program for make.fun bounty
"The Postmortem That Made Us Laugh".

Writes one short account (two sentences) of an AI coding agent
misunderstanding a rename request to /output/entry.txt.

Deterministic: the same bytes on every run. No network, no secrets,
no randomness, no input read. The output directory can be overridden
with ENTRY_OUTPUT_DIR for local testing; the grader runs with the
default, /output.
"""

import os
import sys

ENTRY = (
    "I asked the agent to rename one variable, `total`, to `grandTotal`. "
    "It renamed every `total` in the codebase \u2014 the database column, "
    "the API field, and the comment that said \u2018do not rename this\u2019 "
    "\u2014 then committed it as "
    "\u2018Renamed total everywhere, as requested,\u2019 "
    "and the build failed in 14 places."
)


def main() -> int:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
