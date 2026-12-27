import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from check import check_links_in_file  # noqa: E402


def _write_md(tmpdir, name, content):
    path = Path(tmpdir) / name
    path.write_text(content, encoding="utf-8")
    return path


class CheckLinksTests(unittest.TestCase):

    def test_valid_relative_file_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            _write_md(tmp, "target.md", "target\n")
            page = _write_md(tmp, "page.md", "[text](target.md)\n")
            self.assertEqual(check_links_in_file(page), [])

    def test_broken_relative_file_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = _write_md(tmp, "page.md", "[text](missing.md)\n")
            problems = check_links_in_file(page)
            self.assertEqual(len(problems), 1)
            self.assertIn("link to 'missing.md' does not exist", problems[0])

    def test_valid_relative_directory_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "subdir").mkdir()
            page = _write_md(tmp, "page.md", "[text](subdir)\n")
            self.assertEqual(check_links_in_file(page), [])

    def test_external_http_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = _write_md(tmp, "page.md", "[text](http://example.com)\n")
            self.assertEqual(check_links_in_file(page), [])

    def test_https_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = _write_md(tmp, "page.md", "[text](https://example.com)\n")
            self.assertEqual(check_links_in_file(page), [])

    def test_mailto_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = _write_md(tmp, "page.md", "[text](mailto:someone@example.com)\n")
            self.assertEqual(check_links_in_file(page), [])

    def test_anchor_only_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = _write_md(tmp, "page.md", "[text](#section)\n")
            self.assertEqual(check_links_in_file(page), [])

    def test_valid_link_with_section_suffix(self):
        with tempfile.TemporaryDirectory() as tmp:
            _write_md(tmp, "target.md", "target\n")
            page = _write_md(tmp, "page.md", "[text](target.md#section)\n")
            self.assertEqual(check_links_in_file(page), [])

    def test_broken_link_with_section_suffix(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = _write_md(tmp, "page.md", "[text](missing.md#section)\n")
            problems = check_links_in_file(page)
            self.assertEqual(len(problems), 1)
            self.assertIn("link to 'missing.md#section' does not exist", problems[0])

    def test_link_inside_fenced_backtick_block(self):
        with tempfile.TemporaryDirectory() as tmp:
            content = "```\n[text](missing.md)\n```\n"
            page = _write_md(tmp, "page.md", content)
            self.assertEqual(check_links_in_file(page), [])

    def test_link_inside_fenced_tilde_block(self):
        with tempfile.TemporaryDirectory() as tmp:
            content = "~~~\n[text](missing.md)\n~~~\n"
            page = _write_md(tmp, "page.md", content)
            self.assertEqual(check_links_in_file(page), [])

    def test_correct_line_numbers(self):
        with tempfile.TemporaryDirectory() as tmp:
            content = "one\ntwo\nthree\nfour\n[text](missing.md)\n"
            page = _write_md(tmp, "page.md", content)
            problems = check_links_in_file(page)
            self.assertEqual(len(problems), 1)
            self.assertIn(":5:", problems[0])

    def test_nested_relative_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "docs").mkdir()
            _write_md(tmp, "other.md", "other\n")
            page = _write_md(tmp, "docs/page.md", "[text](../other.md)\n")
            self.assertEqual(check_links_in_file(page), [])

    def test_broken_nested_relative_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "docs").mkdir()
            page = _write_md(tmp, "docs/page.md", "[text](../missing.md)\n")
            problems = check_links_in_file(page)
            self.assertEqual(len(problems), 1)
            self.assertIn("link to '../missing.md' does not exist", problems[0])


    def test_broken_link_inside_single_backtick_inline_code(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = _write_md(tmp, "page.md", "Text `[broken](missing.md)` here.\n")
            self.assertEqual(check_links_in_file(page), [])

    def test_broken_link_inside_longer_backtick_inline_code(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = _write_md(tmp, "page.md", "Text ``[broken](missing.md)`` here.\n")
            self.assertEqual(check_links_in_file(page), [])

    def test_valid_link_outside_inline_code(self):
        with tempfile.TemporaryDirectory() as tmp:
            _write_md(tmp, "target.md", "target\n")
            page = _write_md(tmp, "page.md", "[text](target.md)\n")
            self.assertEqual(check_links_in_file(page), [])

    def test_broken_link_outside_inline_code(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = _write_md(tmp, "page.md", "[text](missing.md)\n")
            problems = check_links_in_file(page)
            self.assertEqual(len(problems), 1)
            self.assertIn("link to 'missing.md' does not exist", problems[0])

    def test_inline_code_and_ordinary_link_same_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = _write_md(
                tmp, "page.md", "`[ignored](missing.md)` and [broken](other.md)\n"
            )
            problems = check_links_in_file(page)
            self.assertEqual(len(problems), 1)
            self.assertIn("link to 'other.md' does not exist", problems[0])


if __name__ == "__main__":
    unittest.main()
