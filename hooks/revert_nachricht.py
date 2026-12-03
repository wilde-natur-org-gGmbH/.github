"""Explain how to rewrite the default message of ``git revert``.

Used as commit-msg hook (``revert-nachricht <file>``). ``git revert`` writes
the header ``Revert "<old header>"`` (and ``Reapply "…"`` for the revert of a
revert). That header does not follow Conventional Commits, so the general
commit message check rejects it with a generic error. This hook stops the
same commit with instructions instead.

``git revert`` itself does not run commit-msg hooks, with or without
``--no-edit``. The hook fires when the message is rewritten with
``git commit --amend -s`` and the header was left unchanged, and on any
other commit that uses such a header.

The way a revert is made in these repositories:

1. ``git revert -s --no-edit <sha>``
2. ``git commit --amend -s``, first line ``revert(<scope>): <title>``; the
   line ``This reverts commit <sha>.`` stays.

A rollback of production runs as a hotfix on a branch
``hotfix/revert-<topic>`` from ``master``.
"""

from __future__ import annotations

import argparse
import re
import sys
from typing import Sequence

try:  # installed package (pre-commit) or ``python -m hooks.revert_nachricht``
    from ._message import clean_commit_message, read_text
except ImportError:  # executed as a plain script: ``python hooks/revert_nachricht.py``
    from _message import clean_commit_message, read_text  # type: ignore[no-redef]

DEFAULT_REVERT = re.compile(r'^(Revert|Reapply) "(?P<old>.*)"\s*$')
# "feat(frontend)!: show x" -> "show x"
OLD_HEADER = re.compile(r"^[a-z]+(?:\([^()\s]+\))?!?: (?P<description>.+)$")
OLD_SCOPE = re.compile(r"^[a-z]+\((?P<scope>[^()\s]+)\)")


def suggestion(old: str) -> str:
    """Suggest a Conventional Commits header for a revert of ``old``."""
    description = old
    scope = "<bereich>"
    match = OLD_HEADER.match(old)
    if match:
        description = match.group("description")
        scope_match = OLD_SCOPE.match(old)
        if scope_match:
            scope = scope_match.group("scope")
    return f"revert({scope}): {description}"


def check(message: str) -> str | None:
    """Return an error text, or None when the header is not a default revert."""
    first_line = message.lstrip("\n").split("\n", 1)[0]
    match = DEFAULT_REVERT.match(first_line)
    if not match:
        return None
    return (
        f"Die Kopfzeile `{first_line}` ist die Standardnachricht von `git revert`\n"
        "und folgt nicht Conventional Commits.\n\n"
        "So geht es:\n"
        "  1. `git commit --amend -s` öffnet die Nachricht im Editor.\n"
        f"  2. Die erste Zeile ändern, zum Beispiel in `{suggestion(match.group('old'))}`.\n"
        "     Die Zeile `This reverts commit …` bleibt stehen.\n\n"
        "In `nala-ai-web` läuft ein Rollback auf Production als Hotfix auf einem\n"
        "Branch `hotfix/revert-<thema>` von `master`; ein Revert auf `develop` ist\n"
        "ein normaler Pull Request nach `develop`. In den übrigen Repos ist ein\n"
        "Revert ein normaler Pull Request auf den Standard-Branch.\n"
        "Regeln: CONTRIBUTING.md des Repos."
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="revert-nachricht",
        description="Explain how to rewrite the default 'Revert \"...\"' header of git revert.",
    )
    parser.add_argument("file", help="commit message file, '-' reads standard input")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    error = check(clean_commit_message(read_text(args.file)))
    if error:
        reconfigure = getattr(sys.stderr, "reconfigure", None)
        if reconfigure is not None:
            reconfigure(encoding="utf-8", errors="replace")
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
