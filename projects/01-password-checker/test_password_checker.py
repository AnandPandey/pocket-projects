import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest import mock

import password_checker


class CheckTest(unittest.TestCase):
    def test_common_password_scores_zero_whatever_its_case(self) -> None:
        for password in ("password", "PASSWORD", "Qwerty"):
            with self.subTest(password=password):
                score, tips = password_checker.check(password)
                self.assertEqual(score, 0)
                self.assertEqual(len(tips), 1)

    def test_empty_password_scores_zero_and_gets_every_tip(self) -> None:
        score, tips = password_checker.check("")
        self.assertEqual(score, 0)
        self.assertEqual(len(tips), 5)

    def test_one_repeated_character_scores_zero_and_says_why(self) -> None:
        for password in ("aaaaaaaaaaaa", "11111111"):
            with self.subTest(password=password):
                score, tips = password_checker.check(password)
                self.assertEqual(score, 0)
                self.assertEqual(len(tips), 1)
                self.assertIn("repeated character", tips[0])

    def test_repeated_letters_among_other_characters_still_score_five(self) -> None:
        self.assertEqual(password_checker.check("Aaaaaaaa1!aa"), (5, []))

    def test_each_rule_adds_one_point(self) -> None:
        self.assertEqual(password_checker.check("abcdefgh")[0], 1)       # 8 characters
        self.assertEqual(password_checker.check("abcdefghijkl")[0], 2)   # 12 characters
        self.assertEqual(password_checker.check("abcdEFGHijkl")[0], 3)   # + mixed case
        self.assertEqual(password_checker.check("abcdEFGH1jkl")[0], 4)   # + a digit
        self.assertEqual(password_checker.check("abcdEFGH1jk!")[0], 5)   # + a symbol

    def test_strong_password_gets_no_tips(self) -> None:
        self.assertEqual(password_checker.check("Tr1cky-Horse-Battery"), (5, []))

    def test_short_password_with_everything_else_misses_only_length_points(self) -> None:
        score, tips = password_checker.check("aB3!")
        self.assertEqual(score, 3)
        self.assertEqual(len(tips), 2)

    def test_every_score_has_a_rating(self) -> None:
        self.assertEqual(len(password_checker.RATINGS), 6)


class MainTest(unittest.TestCase):
    def run_main(self, password: str, interactive: bool) -> str:
        out = io.StringIO()
        with mock.patch.object(password_checker.sys, "stdin") as stdin:
            stdin.isatty.return_value = interactive
            stdin.readline.return_value = password + "\n"
            with mock.patch.object(password_checker.getpass, "getpass", return_value=password):
                with redirect_stdout(out):
                    self.assertEqual(password_checker.main(), 0)
        return out.getvalue()

    def test_prints_score_and_tips(self) -> None:
        output = self.run_main("abcdefgh", interactive=False)
        self.assertIn("Score: 1/5 (weak)", output)
        self.assertIn("Add a digit.", output)

    def test_interactive_mode_uses_the_hidden_prompt(self) -> None:
        output = self.run_main("Tr1cky-Horse-Battery", interactive=True)
        self.assertIn("Score: 5/5 (very strong)", output)

    def test_cancelled_prompt_prints_no_score(self) -> None:
        for error in (KeyboardInterrupt, EOFError):
            with self.subTest(error=error.__name__):
                out, err = io.StringIO(), io.StringIO()
                with mock.patch.object(password_checker.sys, "stdin") as stdin:
                    stdin.isatty.return_value = True
                    with mock.patch.object(password_checker.getpass, "getpass", side_effect=error):
                        with redirect_stdout(out), redirect_stderr(err):
                            self.assertEqual(password_checker.main(), 1)
                self.assertEqual(out.getvalue(), "")
                self.assertEqual(err.getvalue(), "Cancelled.\n")


if __name__ == "__main__":
    unittest.main()
