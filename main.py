#!/usr/bin/env python3
"""Deliver the front page for the news-image-20261129 entry.

The artwork itself -- a broadsheet that sums up Sunday 29 November
2026 in thirty-six stories around a dotted world map -- is drawn by
gen.py and committed to this repository as entry.png. Redrawing is
not this program's job: the grader runs it twice, in a sandbox with
no network and nothing installed beyond the standard library, and
the two runs must land on exactly the same bytes. So main.py does
one small thing well. It finds the shipped page next to itself,
copies it into the directory named by MAKEFUN_OUTPUT_DIR (falling
back to /output when the variable is unset or blank), and then
proves the copy is faithful by hashing both files before it exits.
"""

import hashlib
import os
import shutil
import sys

PAGE_NAME = "entry.png"
ENV_VAR = "MAKEFUN_OUTPUT_DIR"
FALLBACK_DIR = "/output"
READ_BLOCK = 128 * 1024


def page_in_repo() -> str:
    """Absolute path of the entry.png committed beside this file."""
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, PAGE_NAME)


def output_folder() -> str:
    """Where the grader wants the page: the env var, else /output."""
    named = os.environ.get(ENV_VAR)
    if named is None:
        return FALLBACK_DIR
    named = named.strip()
    return named if named else FALLBACK_DIR


def digest(path: str) -> str:
    """SHA-256 of a file, read in blocks so size never matters."""
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(READ_BLOCK)
            if not block:
                break
            hasher.update(block)
    return hasher.hexdigest()


def deliver(source: str, folder: str) -> str:
    """Copy source into folder (making it if needed); return target."""
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, PAGE_NAME)
    shutil.copyfile(source, target)
    return target


def main() -> int:
    source = page_in_repo()
    if not os.path.isfile(source):
        sys.stderr.write("entry.png is missing from the repository\n")
        return 1
    target = deliver(source, output_folder())
    if digest(source) != digest(target):
        sys.stderr.write("the delivered page does not match the repo page\n")
        return 1
    print("wrote", target, "--", os.path.getsize(target),
          "bytes, sha256 verified against the shipped page")
    return 0


if __name__ == "__main__":
    sys.exit(main())
