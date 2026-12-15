#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday -- a make.fun entry.

Writes one line (1-140 characters) about Friday deploys to
/output/entry.txt and prints exactly what it wrote.
"""

import os
import pathlib

# The feature shipped; the evidence trail did not survive contact
# with Friday afternoon, and Monday inherits the mystery.
TEXT = (
    "Friday deploy status: the feature works, the logs are in a "
    "language I invented, and Monday-me just filed a restraining order."
)

assert 1 <= len(TEXT) <= 140, "the gate allows 1 to 140 characters"
assert "\n" not in TEXT, "the line must stay on one line"

OUTPUT_DIR = pathlib.Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    """Write the line to /output/entry.txt and print it back."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(TEXT, encoding="utf-8")
    os.chmod(OUTPUT_FILE, 0o644)
    printed = OUTPUT_FILE.read_text(encoding="utf-8").strip()
    assert printed == TEXT, "entry file must hold exactly the line"
    print(printed)


if __name__ == "__main__":
    main()
