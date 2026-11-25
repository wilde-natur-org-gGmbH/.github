"""Reject texts that contain hints at AI tools or AI co-authors.

Used as commit-msg hook (``ki-hinweise --commit-msg <file>``) and in CI for
pull request titles, descriptions and changelog fragments
(``ki-hinweise <file> ...`` or ``ki-hinweise -`` for standard input).

The patterns live in ``ki-muster.txt`` at the root of the ``.github``
repository. The installed package carries a copy of that file.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

try:  # installed package (pre-commit) or ``python -m hooks.ki_hinweise``
    from ._message import clean_commit_message, read_text
except ImportError:  # executed as a plain script: ``python hooks/ki_hinweise.py``
    from _message import clean_commit_message, read_text  # type: ignore[no-redef]

PATTERN_FILE_NAME = "ki-muster.txt"


@dataclass(frozen=True)
class Pattern:
    regex: re.Pattern[str]
    source: str
    reason: str
    line_number: int


@dataclass(frozen=True)
class Finding:
    location: str
    line_number: int
    line: str
    pattern: Pattern


def default_pattern_file() -> Path:
    """Locate ki-muster.txt next to the installed module or at the repo root."""
    here = Path(__file__).resolve().parent
    for candidate in (here / PATTERN_FILE_NAME, here.parent / PATTERN_FILE_NAME):
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(
        f"{PATTERN_FILE_NAME} not found next to {here} or in its parent directory"
    )


def load_patterns(text: str) -> list[Pattern]:
    """Parse the pattern file format described at the top of ki-muster.txt."""
    patterns: list[Pattern] = []
    comment_block: list[str] = []
    for number, raw in enumerate(text.splitlines(), start=1):
        line = raw.rstrip("\r\n")
        stripped = line.strip()
        if not stripped:
            comment_block = []
            continue
        if stripped.startswith("#"):
            comment_block.append(stripped.lstrip("#").strip())
            continue
        try:
            regex = re.compile(line, re.IGNORECASE | re.MULTILINE)
        except re.error as error:
            raise ValueError(f"{PATTERN_FILE_NAME}:{number}: invalid pattern: {error}") from error
        reason = " ".join(part for part in comment_block if part) or line
        patterns.append(Pattern(regex=regex, source=line, reason=reason, line_number=number))
    if not patterns:
        raise ValueError(f"{PATTERN_FILE_NAME} contains no patterns")
    return patterns


def find_hints(text: str, patterns: Sequence[Pattern], location: str) -> list[Finding]:
    """Return one finding per matching line and pattern."""
    findings: list[Finding] = []
    lines = text.splitlines()
    for pattern in patterns:
        for match in pattern.regex.finditer(text):
            line_number = text.count("\n", 0, match.start()) + 1
            line = lines[line_number - 1] if line_number <= len(lines) else ""
            findings.append(Finding(location, line_number, line.strip(), pattern))
    findings.sort(key=lambda finding: (finding.line_number, finding.pattern.line_number))
    return findings


def format_findings(findings: Sequence[Finding], commit_msg: bool = False) -> str:
    out = ["KI-Hinweis gefunden. Commits, PR-Texte und Changelog nennen keine KI-Werkzeuge"]
    out.append("und keine KI-Mitautoren; Autor ist der Mensch, der die Änderung verantwortet.")
    out.append("")
    for finding in findings:
        out.append(f"{finding.location}:{finding.line_number}: {finding.line}")
        out.append(f"  Grund: {finding.pattern.reason}")
        out.append(f"  Muster: ki-muster.txt, Zeile {finding.pattern.line_number}")
    out.append("")
    out.append("Bitte die Zeile entfernen oder umformulieren. Ein automatischer Review heißt")
    out.append("im Text „unabhängiger Review“, ohne Modell- oder Werkzeugnamen.")
    if commit_msg:
        out.append("Die abgelehnte Nachricht liegt in .git/COMMIT_EDITMSG und lässt sich mit")
        out.append("`git commit -e -F .git/COMMIT_EDITMSG` erneut bearbeiten.")
    return "\n".join(out)


def _safe_stderr() -> None:
    """Write UTF-8 even where Windows would pick a legacy code page for pipes."""
    reconfigure = getattr(sys.stderr, "reconfigure", None)
    if reconfigure is not None:
        reconfigure(encoding="utf-8", errors="replace")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ki-hinweise",
        description="Reject AI attribution lines and AI co-authors in commit messages and texts.",
    )
    parser.add_argument("files", nargs="+", help="files to check, '-' reads standard input")
    parser.add_argument(
        "--commit-msg",
        action="store_true",
        help="treat the input as a git commit message (drop comment lines and the diff below the scissors line)",
    )
    parser.add_argument(
        "--patterns",
        type=Path,
        default=None,
        help=f"pattern file (default: the bundled {PATTERN_FILE_NAME})",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    pattern_file = args.patterns or default_pattern_file()
    patterns = load_patterns(pattern_file.read_text(encoding="utf-8"))

    findings: list[Finding] = []
    for source in args.files:
        text = read_text(source)
        if args.commit_msg:
            text = clean_commit_message(text)
        location = "stdin" if source == "-" else source
        findings.extend(find_hints(text, patterns, location))

    if findings:
        _safe_stderr()
        print(format_findings(findings, commit_msg=args.commit_msg), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
