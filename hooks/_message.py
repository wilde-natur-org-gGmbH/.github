"""Helpers for reading commit messages and other texts."""

from __future__ import annotations

import sys
from pathlib import Path

# Git puts this line into the message template of "git commit -v"; everything
# below it is the diff and never becomes part of the commit message.
SCISSORS = "------------------------ >8 ------------------------"


def read_text(source: str) -> str:
    """Read a file as UTF-8, or standard input when ``source`` is ``-``."""
    if source == "-":
        return sys.stdin.buffer.read().decode("utf-8", errors="replace")
    return Path(source).read_text(encoding="utf-8", errors="replace")


def clean_commit_message(raw: str, comment_char: str = "#") -> str:
    """Return the message the way git stores it with the default cleanup.

    Comment lines and everything below the scissors line are removed.
    """
    kept: list[str] = []
    for line in raw.splitlines():
        if line.startswith(comment_char) and SCISSORS in line:
            break
        if line.startswith(comment_char):
            continue
        kept.append(line)
    return "\n".join(kept).strip("\n")
