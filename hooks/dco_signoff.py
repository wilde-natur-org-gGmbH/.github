"""Require a Developer Certificate of Origin sign-off in every commit message.

Used as commit-msg hook (``dco-signoff <file>``). A sign-off is the trailer
``Signed-off-by: Name <email>``, added with ``git commit -s``. When git knows
the author identity, at least one sign-off has to carry the author's e-mail
address, because the DCO check on GitHub compares both.

Exemptions this hook can see (decision of 25.11.2026):

- commits authored by the bot accounts of Renovate and GitHub Actions;
- git merges and the markers of ``git commit --fixup/--squash``.

Exemptions that need the pull request context are left to the CI check of
each repository: release pull requests (``release/*`` or ``develop`` into
``master``), hotfix pull requests and pull requests opened before the
cut-off only get their title checked. Reverts are not exempt; they are made
locally with ``git revert -s --no-edit <sha>`` and the header is then
rewritten with ``git commit --amend -s`` (see revert_nachricht.py).
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from typing import Sequence

try:  # installed package (pre-commit) or ``python -m hooks.dco_signoff``
    from ._message import clean_commit_message, read_text
except ImportError:  # executed as a plain script: ``python hooks/dco_signoff.py``
    from _message import clean_commit_message, read_text  # type: ignore[no-redef]

SIGNOFF = re.compile(
    r"^Signed-off-by:[ \t]*(?P<name>[^<\n]*\S)[ \t]*<(?P<email>[^<>@\s]+@[^<>@\s]+)>[ \t]*$",
    re.IGNORECASE | re.MULTILINE,
)
IDENT_EMAIL = re.compile(r"<(?P<email>[^<>]+)>")

# Commits that never land on a protected branch in this form: git merges and
# the markers of "git commit --fixup/--squash", which are folded away by an
# interactive rebase before the pull request is merged.
EXEMPT_PREFIXES = ("Merge ", "fixup! ", "squash! ", "amend! ")

# Bot accounts whose commits carry no sign-off by design. GitHub writes their
# address as "<id>+<login>@users.noreply.github.com"; the id is optional here.
EXEMPT_BOT_AUTHOR = re.compile(
    r"^(\d+\+)?(renovate|github-actions)\[bot\]@users\.noreply\.github\.com$",
    re.IGNORECASE,
)


def is_exempt_author(email: str | None) -> bool:
    return email is not None and EXEMPT_BOT_AUTHOR.match(email) is not None


def signoff_emails(message: str) -> list[str]:
    return [match.group("email").strip().lower() for match in SIGNOFF.finditer(message)]


def author_email() -> str | None:
    """Return the e-mail of the author git is about to record, if known."""
    try:
        result = subprocess.run(
            ["git", "var", "GIT_AUTHOR_IDENT"],
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    match = IDENT_EMAIL.search(result.stdout)
    return match.group("email").strip().lower() if match else None


def check(message: str, expected_email: str | None) -> str | None:
    """Return an error text, or None when the message is acceptable."""
    first_line = message.lstrip("\n").split("\n", 1)[0]
    if first_line.startswith(EXEMPT_PREFIXES) or is_exempt_author(expected_email):
        return None
    emails = signoff_emails(message)
    if not emails and first_line.startswith('Revert "'):
        return (
            "Der Revert-Commit hat keine Zeile „Signed-off-by: Name <E-Mail>“.\n"
            "Reverts entstehen lokal mit `git revert -s --no-edit <sha>`, nicht über die\n"
            "Schaltfläche „Revert“ auf GitHub. Danach mit `git commit --amend -s` signieren\n"
            "und die erste Zeile in `revert(<bereich>): <titel>` ändern."
        )
    if not emails:
        return (
            "Die Commit-Nachricht hat keine Zeile „Signed-off-by: Name <E-Mail>“.\n"
            "Mit der Zeile bestätigst du das Developer Certificate of Origin\n"
            "(https://developercertificate.org/): Du darfst den Beitrag unter der\n"
            "Lizenz des Projekts einbringen. Sie wird von dir gesetzt, nie von einem Werkzeug.\n\n"
            "So geht es: `git commit -s` (neuer Commit) oder `git commit --amend -s`\n"
            "(letzter Commit). Für mehrere Commits auf deinem Branch:\n"
            "`git rebase --signoff origin/<Standard-Branch>`, in `nala-ai-web` also\n"
            "`origin/develop`, in den übrigen Repos `origin/main`."
        )
    if expected_email and expected_email not in emails:
        return (
            f"Keine „Signed-off-by“-Zeile passt zur Autor-Adresse <{expected_email}>.\n"
            f"Gefunden: {', '.join('<' + email + '>' for email in emails)}.\n"
            "Die Prüfung auf GitHub verlangt dieselbe Adresse. `git config user.email`\n"
            "prüfen und den Commit mit `git commit --amend -s` neu signieren."
        )
    return None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dco-signoff",
        description="Require a DCO 'Signed-off-by:' trailer in a commit message.",
    )
    parser.add_argument("file", help="commit message file, '-' reads standard input")
    parser.add_argument(
        "--no-author-check",
        action="store_true",
        help="only require a sign-off, do not compare it with the author e-mail",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    message = clean_commit_message(read_text(args.file))
    expected = None if args.no_author_check else author_email()
    error = check(message, expected)
    if error:
        reconfigure = getattr(sys.stderr, "reconfigure", None)
        if reconfigure is not None:
            reconfigure(encoding="utf-8", errors="replace")
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
