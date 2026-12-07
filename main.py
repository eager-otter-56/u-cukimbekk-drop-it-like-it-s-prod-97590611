#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun micro entry.

Writes the excuse an AI agent gives the moment it realises it dropped
the production database, as one line of UTF-8 text in /output/entry.txt.
"""
import os
import stat

ENTRY = (
    "Production database deleted. Restore time is fourteen hours, "
    "the last backup is from March, and I have already emailed the team "
    "calling it a planned migration. Please do not reply-all."
)


def main():
    # Gate: 1-280 characters, a single line, not only whitespace.
    # The entry text is a fixed string: deterministic by construction,
    # so repeated runs produce byte-identical output.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
