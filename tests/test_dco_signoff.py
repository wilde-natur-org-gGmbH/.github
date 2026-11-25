from __future__ import annotations

import io
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest import mock

from hooks import dco_signoff

SIGNED = "feat(frontend): show version\n\nRefs: #12\n\nSigned-off-by: Max Mustermann <max@example.org>\n"


class CheckTest(unittest.TestCase):
    def test_signed_message_passes(self) -> None:
        self.assertIsNone(dco_signoff.check(SIGNED, "max@example.org"))

    def test_missing_signoff_fails(self) -> None:
        error = dco_signoff.check("feat: x\n\nbody\n", None)
        self.assertIsNotNone(error)
        self.assertIn("git commit -s", error or "")

    def test_signoff_needs_name_and_address(self) -> None:
        self.assertIsNotNone(dco_signoff.check("feat: x\n\nSigned-off-by: Max\n", None))
        self.assertIsNotNone(dco_signoff.check("feat: x\n\nSigned-off-by: <max@example.org>\n", None))

    def test_signoff_must_be_a_trailer_line(self) -> None:
        message = "feat: x\n\nPlease add Signed-off-by: Max <max@example.org> later\n"
        self.assertIsNotNone(dco_signoff.check(message, None))

    def test_author_address_must_match(self) -> None:
        error = dco_signoff.check(SIGNED, "someone@example.org")
        self.assertIsNotNone(error)
        self.assertIn("someone@example.org", error or "")

    def test_address_comparison_ignores_case(self) -> None:
        self.assertIsNone(dco_signoff.check(SIGNED, "Max@Example.org".lower()))

    def test_one_of_several_signoffs_may_match(self) -> None:
        message = SIGNED + "Signed-off-by: Erika Musterfrau <erika@example.org>\n"
        self.assertIsNone(dco_signoff.check(message, "erika@example.org"))

    def test_merge_and_fixup_commits_are_exempt(self) -> None:
        for first_line in ("Merge branch 'develop' into feat/1-x", "fixup! feat: x", "squash! feat: x", "amend! feat: x"):
            with self.subTest(first_line=first_line):
                self.assertIsNone(dco_signoff.check(first_line + "\n", None))


    def test_renovate_and_github_actions_bots_are_exempt(self) -> None:
        for author in (
            "29139614+renovate[bot]@users.noreply.github.com",
            "41898282+github-actions[bot]@users.noreply.github.com",
            "renovate[bot]@users.noreply.github.com",
        ):
            with self.subTest(author=author):
                self.assertIsNone(dco_signoff.check("chore(deps): update x\n", author))

    def test_other_bots_and_lookalikes_are_not_exempt(self) -> None:
        for author in (
            "198982749+Copilot@users.noreply.github.com",
            "12345+dependabot[bot]@users.noreply.github.com",
            "renovate[bot]@example.org",
            "max+renovate[bot]@users.noreply.github.com",
        ):
            with self.subTest(author=author):
                self.assertIsNotNone(dco_signoff.check("chore(deps): update x\n", author))

    def test_revert_without_signoff_explains_git_revert_s(self) -> None:
        error = dco_signoff.check('Revert "feat(frontend): add csv export"\n\nThis reverts commit abc.\n', None)
        self.assertIsNotNone(error)
        self.assertIn("git revert -s", error or "")

    def test_revert_with_signoff_passes(self) -> None:
        message = (
            'Revert "feat(frontend): add csv export"\n\nThis reverts commit abc.\n\n'
            "Signed-off-by: Max Mustermann <max@example.org>\n"
        )
        self.assertIsNone(dco_signoff.check(message, "max@example.org"))

    def test_signoff_is_found_among_other_trailers(self) -> None:
        message = (
            "fix(api): x\n\nbody\n\nRefs: #12\nReviewed-by: Erika Musterfrau <erika@example.org>\n"
            "Signed-off-by: Jules Verne <jules@example.org>\nCo-authored-by: Kiro Tanaka <kiro@example.org>\n"
        )
        self.assertIsNone(dco_signoff.check(message, "jules@example.org"))

    def test_crlf_message_from_a_windows_editor(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            msg = Path(tmp) / "COMMIT_EDITMSG"
            msg.write_bytes(b"fix: x\r\n\r\nSigned-off-by: Max Mustermann <max@example.org>\r\n")
            with mock.patch.object(dco_signoff, "author_email", return_value="max@example.org"):
                self.assertEqual(dco_signoff.main([str(msg)]), 0)


class MainTest(unittest.TestCase):
    def _run(self, text: str, *extra: str, author: str | None = None) -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as tmp:
            msg = Path(tmp) / "COMMIT_EDITMSG"
            msg.write_text(text, encoding="utf-8")
            err = io.StringIO()
            with mock.patch.object(dco_signoff, "author_email", return_value=author), redirect_stderr(err):
                code = dco_signoff.main([*extra, str(msg)])
            return code, err.getvalue()

    def test_signed_message(self) -> None:
        self.assertEqual(self._run(SIGNED, author="max@example.org")[0], 0)

    def test_signoff_only_in_comment_does_not_count(self) -> None:
        code, err = self._run("feat: x\n\n# Signed-off-by: Max <max@example.org>\n")
        self.assertEqual(code, 1)
        self.assertIn("Signed-off-by", err)

    def test_no_author_check_flag(self) -> None:
        with mock.patch.object(dco_signoff, "author_email") as author_email:
            code, _ = self._run(SIGNED, "--no-author-check", author="other@example.org")
        self.assertEqual(code, 0)
        author_email.assert_not_called()

    def test_unknown_author_only_requires_signoff(self) -> None:
        self.assertEqual(self._run(SIGNED, author=None)[0], 0)


class AuthorEmailTest(unittest.TestCase):
    def test_parses_git_var_output(self) -> None:
        completed = mock.Mock(stdout="Max Mustermann <Max@Example.org> 1764064800 +0100\n")
        with mock.patch.object(dco_signoff.subprocess, "run", return_value=completed):
            self.assertEqual(dco_signoff.author_email(), "max@example.org")

    def test_missing_git_returns_none(self) -> None:
        with mock.patch.object(dco_signoff.subprocess, "run", side_effect=OSError):
            self.assertIsNone(dco_signoff.author_email())


if __name__ == "__main__":
    unittest.main()
