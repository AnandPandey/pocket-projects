import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import todo_cli


class ItemsTest(unittest.TestCase):
    def test_add_appends_an_open_item(self) -> None:
        items: list[dict] = []
        todo_cli.add(items, "  buy milk ")
        self.assertEqual(items, [{"text": "buy milk", "done": False}])

    def test_add_rejects_empty_text(self) -> None:
        for text in ("", "   "):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    todo_cli.add([], text)

    def test_mark_done_reopen_and_remove_use_one_based_numbers(self) -> None:
        items = [{"text": "a", "done": False}, {"text": "b", "done": False}]
        todo_cli.mark_done(items, 2)
        self.assertEqual([item["done"] for item in items], [False, True])
        todo_cli.reopen(items, 2)
        self.assertEqual([item["done"] for item in items], [False, False])
        todo_cli.remove(items, 1)
        self.assertEqual(items, [{"text": "b", "done": False}])

    def test_numbers_outside_the_list_are_rejected(self) -> None:
        items = [{"text": "a", "done": False}]
        for number in (0, -1, 2):
            with self.subTest(number=number):
                with self.assertRaises(ValueError):
                    todo_cli.mark_done(items, number)
                with self.assertRaises(ValueError):
                    todo_cli.reopen(items, number)
                with self.assertRaises(ValueError):
                    todo_cli.remove(items, number)
        self.assertEqual(len(items), 1)

    def test_format_items(self) -> None:
        self.assertEqual(todo_cli.format_items([]), "Nothing to do.")
        items = [{"text": "a", "done": True}, {"text": "b", "done": False}]
        self.assertEqual(todo_cli.format_items(items), "1. [x] a\n2. [ ] b")


class CommandLineTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.file = Path(self.tmp.name) / "todo.json"

    def run_cli(self, *args: str) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = todo_cli.main(["--file", str(self.file), *args])
        return code, out.getvalue(), err.getvalue()

    def test_the_list_is_saved_between_runs(self) -> None:
        self.assertEqual(self.run_cli("add", "buy milk")[0], 0)
        self.assertEqual(self.run_cli("add", "call Asha")[0], 0)
        self.run_cli("done", "1")
        code, out, _ = self.run_cli("list")
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "1. [x] buy milk\n2. [ ] call Asha")

    def test_reopen_marks_a_completed_item_as_pending(self) -> None:
        self.run_cli("add", "buy milk")
        self.run_cli("add", "call Asha")
        self.run_cli("done", "1")
        self.run_cli("done", "2")
        self.assertEqual(
            self.run_cli("reopen", "1"),
            (0, "1. [ ] buy milk\n2. [x] call Asha\n", ""),
        )
        self.assertEqual(self.run_cli("list"), (0, "1. [ ] buy milk\n2. [x] call Asha\n", ""))

    def test_reopen_on_a_pending_item_leaves_it_pending(self) -> None:
        self.run_cli("add", "buy milk")
        self.assertEqual(self.run_cli("reopen", "1"), (0, "1. [ ] buy milk\n", ""))

    def test_reopen_rejects_invalid_numbers_without_saving(self) -> None:
        self.run_cli("add", "only item")
        self.run_cli("done", "1")
        before = self.file.read_bytes()
        for number, message in (
            ("0", "there is no item 0"),
            ("-1", "there is no item -1"),
            ("2", "there is no item 2"),
        ):
            with self.subTest(number=number):
                code, out, err = self.run_cli("reopen", number)
                self.assertEqual((code, out), (2, ""))
                self.assertIn(message, err)
                self.assertEqual(self.file.read_bytes(), before)

    def test_reopen_does_not_create_a_missing_file(self) -> None:
        code, _, err = self.run_cli("reopen", "1")
        self.assertEqual(code, 2)
        self.assertIn("there is no item 1", err)
        self.assertFalse(self.file.exists())

    def test_edit_trims_text_and_keeps_each_items_status(self) -> None:
        self.run_cli("add", "buy milk")
        self.run_cli("add", "call Asha")
        self.run_cli("done", "1")
        self.assertEqual(
            self.run_cli("edit", "2", "  call Ravi  "),
            (0, "1. [x] buy milk\n2. [ ] call Ravi\n", ""),
        )
        expected = "1. [x] दूध लाना\n2. [ ] call Ravi\n"
        self.assertEqual(self.run_cli("edit", "1", "दूध लाना"), (0, expected, ""))
        self.assertEqual(self.run_cli("list"), (0, expected, ""))

    def test_edit_rejects_invalid_numbers_and_blank_text_without_saving(self) -> None:
        self.run_cli("add", "only item")
        before = self.file.read_bytes()
        for number, text, message in (
            ("0", "new", "there is no item 0"),
            ("-1", "new", "there is no item -1"),
            ("2", "new", "there is no item 2"),
            ("1", "", "a to-do item cannot be empty"),
            ("1", "  \t ", "a to-do item cannot be empty"),
        ):
            with self.subTest(number=number, text=text):
                code, out, err = self.run_cli("edit", number, text)
                self.assertEqual((code, out), (2, ""))
                self.assertIn(message, err)
                self.assertEqual(self.file.read_bytes(), before)

    def test_edit_does_not_create_a_missing_file(self) -> None:
        code, _, err = self.run_cli("edit", "1", "new")
        self.assertEqual(code, 2)
        self.assertIn("there is no item 1", err)
        self.assertFalse(self.file.exists())

    def test_list_open_keeps_original_numbers_without_changing_the_list(self) -> None:
        for text in ("buy milk", "call Asha", "pay rent", "send report"):
            self.run_cli("add", text)
        self.run_cli("done", "1")
        self.run_cli("done", "3")
        before = self.file.read_bytes()

        expected = "2. [ ] call Asha\n4. [ ] send report\n"
        self.assertEqual(self.run_cli("list", "--open"), (0, expected, ""))
        self.assertEqual(self.file.read_bytes(), before)
        full = "1. [x] buy milk\n2. [ ] call Asha\n3. [x] pay rent\n4. [ ] send report\n"
        self.assertEqual(self.run_cli("list"), (0, full, ""))

    def test_list_open_when_everything_is_done(self) -> None:
        self.run_cli("add", "buy milk")
        self.run_cli("done", "1")
        self.assertEqual(self.run_cli("list", "--open"), (0, "Nothing left to do.\n", ""))

    def test_list_open_without_a_file(self) -> None:
        self.assertEqual(self.run_cli("list", "--open"), (0, "Nothing to do.\n", ""))
        self.assertFalse(self.file.exists())

    def test_non_ascii_text_is_stored_as_written(self) -> None:
        self.run_cli("add", "दूध लाना")
        self.assertIn("दूध लाना", self.file.read_text(encoding="utf-8"))
        self.assertEqual(json.loads(self.file.read_text(encoding="utf-8"))[0]["text"], "दूध लाना")

    def test_a_bad_number_is_an_error_and_changes_nothing(self) -> None:
        self.run_cli("add", "only item")
        before = self.file.read_text(encoding="utf-8")
        code, _, err = self.run_cli("done", "5")
        self.assertEqual(code, 2)
        self.assertIn("there is no item 5", err)
        self.assertEqual(self.file.read_text(encoding="utf-8"), before)

    def test_list_does_not_create_the_file(self) -> None:
        code, out, _ = self.run_cli("list")
        self.assertEqual((code, out.strip()), (0, "Nothing to do."))
        self.assertFalse(self.file.exists())

    def test_reading_a_directory_reports_an_error(self) -> None:
        self.file.mkdir()
        self.assertEqual(self.run_cli("list"), (2, "", f"error: cannot read {self.file}\n"))

    def test_failed_save_does_not_print_the_unsaved_list(self) -> None:
        self.file = self.file.parent / "missing" / "todo.json"
        result = self.run_cli("add", "buy milk")
        self.assertEqual(result, (2, "", f"error: cannot save {self.file}\n"))

    def check_damaged_file(self, content: bytes) -> None:
        """Every command must report the damaged file and leave it as it was."""
        commands = (
            ["list"],
            ["add", "x"],
            ["edit", "1", "x"],
            ["done", "1"],
            ["reopen", "1"],
            ["remove", "1"],
        )
        for args in commands:
            with self.subTest(content=content, args=args):
                self.file.write_bytes(content)
                code, out, err = self.run_cli(*args)
                self.assertEqual((code, out), (2, ""))
                self.assertEqual(err, f"error: {self.file} is not a valid to-do list\n")
                self.assertEqual(self.file.read_bytes(), content)

    def test_invalid_json_is_an_error_and_changes_nothing(self) -> None:
        for content in (b"{oops", b"", b"\xff\xfe"):
            self.check_damaged_file(content)

    def test_wrong_shape_is_an_error_and_changes_nothing(self) -> None:
        for content in (
            b'{"a": 1}',
            b"null",
            b'["buy milk"]',
            b'[{"text": "a"}]',
            b'[{"done": false}]',
            b'[{"text": 1, "done": false}]',
            b'[{"text": "a", "done": "no"}]',
            b'[{"text": "a", "done": false}, 5]',
        ):
            self.check_damaged_file(content)


if __name__ == "__main__":
    unittest.main()
