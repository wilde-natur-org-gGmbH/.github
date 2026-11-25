from __future__ import annotations

import io
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path

from hooks import revert_nachricht

SIGNOFF = "Signed-off-by: Max Mustermann <max@example.org>"


class CheckTest(unittest.TestCase):
    def test_default_revert_header_fails_with_instructions(self) -> None:
        message = f'Revert "feat(frontend): show station names"\n\nThis reverts commit abc1234.\n\n{SIGNOFF}\n'
        error = revert_nachricht.check(message)
        self.assertIsNotNone(error)
        self.assertIn("git commit --amend -s", error or "")
        self.assertIn("revert(frontend): show station names", error or "")
        self.assertIn("hotfix/revert-<thema>", error or "")

    def test_reapply_header_fails(self) -> None:
        error = revert_nachricht.check('Reapply "fix(backend): reject empty ids"\n')
        self.assertIn("revert(backend): reject empty ids", error or "")

    def test_old_header_without_conventional_form_gets_placeholder_scope(self) -> None:
        error = revert_nachricht.check('Revert "Add BINGO logo"\n')
        self.assertIn("revert(<bereich>): Add BINGO logo", error or "")

    def test_rewritten_revert_passes(self) -> None:
        message = f"revert(frontend): show station names\n\nThis reverts commit abc1234.\n\n{SIGNOFF}\n"
        self.assertIsNone(revert_nachricht.check(message))

    def test_other_messages_pass(self) -> None:
        for message in ("feat(frontend): show x\n", "Merge branch 'develop'\n", 'docs: explain "Revert" button\n'):
            self.assertIsNone(revert_nachricht.check(message), message)


class MainTest(unittest.TestCase):
    def run_main(self, text: str) -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "COMMIT_EDITMSG"
            path.write_text(text, encoding="utf-8")
            stderr = io.StringIO()
            with redirect_stderr(stderr):
                code = revert_nachricht.main([str(path)])
        return code, stderr.getvalue()

    def test_comment_lines_are_ignored(self) -> None:
        code, _ = self.run_main('# Revert "feat: x"\nrevert(frontend): show x\n')
        self.assertEqual(code, 0)

    def test_exit_code_and_message(self) -> None:
        code, err = self.run_main('Revert "feat(api): add field"\n\nThis reverts commit abc1234.\n')
        self.assertEqual(code, 1)
        self.assertIn("revert(api): add field", err)


if __name__ == "__main__":
    unittest.main()
