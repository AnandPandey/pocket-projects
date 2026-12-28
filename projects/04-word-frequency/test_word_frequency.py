import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import word_frequency as wf


class CountWordsTest(unittest.TestCase):
    def test_counts_ignoring_case_and_punctuation(self) -> None:
        counts = wf.count_words("The cat. THE hat! the End?")
        self.assertEqual(counts["the"], 3)
        self.assertEqual(counts["cat"], 1)
        
    def test_curly_apostrophes_match_straight_apostrophes(self) -> None:
        self.assertEqual(wf.count_words("don\u2019t stop, don't stop"),
                         {"don't": 2, "stop": 2})
        
    def test_curly_quotes_around_a_word_are_ignored(self) -> None:
        self.assertEqual(wf.count_words("\u2018hello\u2019"), {"hello": 1}) 
           
    def test_apostrophes_stay_inside_a_word(self) -> None:
        self.assertEqual(wf.count_words("don't stop, it's fine"),
                         {"don't": 1, "stop": 1, "it's": 1, "fine": 1})

    def test_digits_and_underscores_are_not_words(self) -> None:
        self.assertEqual(wf.count_words("42 _ 7_up"), {"up": 1})

    def test_min_length_drops_short_words(self) -> None:
        self.assertEqual(wf.count_words("a an the word", min_length=3), {"the": 1, "word": 1})

    def test_ignored_words_are_not_counted(self) -> None:
        self.assertEqual(wf.count_words("The cat and the hat", ignored={"the", "and"}),
                         {"cat": 1, "hat": 1})

    def test_accented_letters_are_kept(self) -> None:
        self.assertEqual(wf.count_words("Café café NAÏVE"), {"café": 2, "naïve": 1})

    def test_hindi(self) -> None:
        self.assertEqual(wf.count_words("हिंदी भाषा हिंदी"), {"हिंदी": 2, "भाषा": 1})

    def test_bengali(self) -> None:
        self.assertEqual(wf.count_words("বাংলা ভাষা বাংলা"), {"বাংলা": 2, "ভাষা": 1})

    def test_tamil(self) -> None:
        self.assertEqual(wf.count_words("தமிழ் மொழி தமிழ்"), {"தமிழ்": 2, "மொழி": 1})

    def test_english_and_hindi(self) -> None:
        self.assertEqual(wf.count_words("Hello, दुनिया! HELLO दुनिया।"),
                         {"hello": 2, "दुनिया": 2})

    def test_ignore_word_with_vowel_sign(self) -> None:
        self.assertEqual(wf.count_words("राम का घर", ignored={"का"}), {"राम": 1, "घर": 1})

    def test_marks_need_a_letter_and_apostrophes_must_be_internal(self) -> None:
        self.assertEqual(wf.count_words("\u0301 'Cafe\u0301' a''b x'\u0301y"),
                         {"cafe\u0301": 1, "a": 1, "b": 1, "x": 1, "y": 1})

    def test_empty_text(self) -> None:
        self.assertEqual(wf.count_words(""), {})


class TopTest(unittest.TestCase):
    def test_orders_by_count_then_alphabetically(self) -> None:
        counts = wf.count_words("b b a a c")
        self.assertEqual(wf.top(counts, 2), [("a", 2), ("b", 2)])

    def test_asking_for_more_than_exists_returns_everything(self) -> None:
        self.assertEqual(wf.top(wf.count_words("x y"), 10), [("x", 1), ("y", 1)])


class FormatTest(unittest.TestCase):
    def test_aligns_columns(self) -> None:
        self.assertEqual(wf.format_table([("cat", 3), ("elephant", 1)]),
                         "cat       3\nelephant  1")

    def test_no_rows(self) -> None:
        self.assertEqual(wf.format_table([]), "No words found.")


class MainTest(unittest.TestCase):
    def run_main(self, *argv: str, stdin: str = "") -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(wf.sys, "stdin", io.StringIO(stdin)):
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = wf.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def test_reads_standard_input(self) -> None:
        code, out, _ = self.run_main(stdin="the cat and the hat")
        self.assertEqual(code, 0)
        self.assertEqual(out.splitlines()[0], "the  2")

    def test_reads_a_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "notes.txt"
            path.write_text("one two two", encoding="utf-8")
            code, out, _ = self.run_main(str(path), "--top", "1")
        self.assertEqual((code, out.strip()), (0, "two  2"))

    def test_missing_file_is_an_error(self) -> None:
        code, out, err = self.run_main("no-such-file.txt")
        self.assertEqual((code, out), (2, ""))
        self.assertIn("cannot read", err)

    def test_non_utf8_file_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "latin.txt"
            path.write_bytes(b"caf\xe9 caf\xe9")
            code, out, err = self.run_main(str(path))
        self.assertEqual((code, out), (2, ""))
        self.assertIn(path.name, err)
        self.assertEqual(len(err.splitlines()), 1)

    def test_utf16_without_bom_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "no_bom.txt"
            path.write_bytes(b"A\x00B\x00")
            code, out, err = self.run_main(str(path), "--encoding", "utf-16")
        self.assertEqual((code, out), (2, ""))
        self.assertIn(path.name, err)
        self.assertEqual(len(err.splitlines()), 1)

    def test_encoding_option_reads_latin1_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "latin.txt"
            path.write_bytes(b"caf\xe9 caf\xe9")
            code, out, err = self.run_main(str(path), "--encoding", "latin-1")
        self.assertEqual((code, out.strip(), err), (0, "café  2", ""))

    def test_unknown_encoding_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "notes.txt"
            path.write_text("hello", encoding="utf-8")
            for name in ("nonsense", "rot13"):
                with self.subTest(encoding=name):
                    code, out, err = self.run_main(str(path), "--encoding", name)
                    self.assertEqual((code, out), (2, ""))
                    self.assertIn("unknown encoding", err)
                    self.assertEqual(len(err.splitlines()), 1)

    def test_encoding_option_does_not_affect_stdin(self) -> None:
        code, out, _ = self.run_main("--encoding", "ascii", stdin="café café")
        self.assertEqual((code, out.strip()), (0, "café  2"))

    def run_with_ignore_file(self, content: bytes, text: str) -> tuple[int, str, str]:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "stop.txt"
            path.write_bytes(content)
            return self.run_main("--ignore", str(path), stdin=text)

    def test_ignore_file_skips_words_in_any_case(self) -> None:
        result = self.run_with_ignore_file(b"THE\nand\n", "The cat AND the hat")
        self.assertEqual(result, (0, "cat  1\nhat  1\n", ""))

    def test_ignore_file_may_have_blank_lines_and_spaces(self) -> None:
        result = self.run_with_ignore_file(b"\n  the \r\n   \n\tand\n\n", "the cat and the hat")
        self.assertEqual(result, (0, "cat  1\nhat  1\n", ""))

    def test_ignore_file_is_read_as_utf8(self) -> None:
        text = "और घर été cat"
        for encoding in ("utf-8", "utf-8-sig"):
            with self.subTest(encoding=encoding):
                result = self.run_with_ignore_file("और\nÉTÉ\n".encode(encoding), text)
                self.assertEqual(result, (0, "cat  1\nघर   1\n", ""))
                
    def test_ignore_file_normalizes_curly_apostrophes(self) -> None:
        result = self.run_with_ignore_file("don\u2019t\n".encode("utf-8"),
                                           "don't stop don\u2019t")
        self.assertEqual(result, (0, "stop  1\n", ""))
        
    def test_missing_ignore_file_is_an_error(self) -> None:
        code, out, err = self.run_main("--ignore", "no-such-file.txt", stdin="the cat")
        self.assertEqual((code, out), (2, ""))
        self.assertIn("error: cannot read no-such-file.txt", err)

    def test_ignore_file_that_is_not_utf8_is_an_error(self) -> None:
        code, out, err = self.run_with_ignore_file(b"\xff\xfet\x00", "the cat")
        self.assertEqual((code, out), (2, ""))
        self.assertIn("not UTF-8 text", err)

    def test_non_positive_numbers_are_rejected(self) -> None:
        for option in ("--top", "--min-length"):
            with self.subTest(option=option):
                with contextlib.redirect_stderr(io.StringIO()):
                    with self.assertRaises(SystemExit) as raised:
                        wf.main([option, "0"])
                self.assertEqual(raised.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
