import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import flashcards

DECK = [
    {"question": "Capital of France?", "answer": "Paris"},
    {"question": "Capital of Japan?", "answer": "Tokyo"},
]


def fake_io(answers):
    """ask/tell pair for tests: answers are given in order, output is kept."""
    given, told = iter(answers), []
    return (lambda prompt: next(given)), told.append, told


class LogicTest(unittest.TestCase):
    def test_due_cards_per_session_number(self) -> None:
        boxes = {"a": 1, "b": 2, "c": 3, "d": 4, "e": 5}
        deck = [{"question": q, "answer": "x"} for q in boxes]
        due = lambda session: [c["question"] for c in flashcards.due_cards(deck, boxes, session)]
        self.assertEqual(due(1), ["a"])
        self.assertEqual(due(2), ["a", "b"])
        self.assertEqual(due(3), ["a"])
        self.assertEqual(due(4), ["a", "b", "c"])
        self.assertEqual(due(8), ["a", "b", "c", "d"])
        self.assertEqual(due(16), ["a", "b", "c", "d", "e"])

    def test_a_card_with_no_saved_box_starts_in_box_1(self) -> None:
        self.assertEqual(flashcards.due_cards(DECK, {}, 1), DECK)

    def test_moving_up_down_and_the_box_5_limit(self) -> None:
        self.assertEqual(flashcards.move(1, True), 2)
        self.assertEqual(flashcards.move(4, True), 5)
        self.assertEqual(flashcards.move(5, True), 5)
        self.assertEqual(flashcards.move(5, False), 1)
        self.assertEqual(flashcards.move(1, False), 1)

    def test_answers_ignore_case_and_surrounding_spaces(self) -> None:
        self.assertTrue(flashcards.is_correct("  paris ", "Paris"))
        self.assertFalse(flashcards.is_correct("London", "Paris"))


class SessionTest(unittest.TestCase):
    def test_a_session_moves_cards_and_counts_up(self) -> None:
        ask, tell, told = fake_io(["paris", "Osaka"])
        progress = flashcards.run_session(DECK, {"session": 0, "boxes": {}}, ask, tell)
        self.assertEqual(progress["session"], 1)
        self.assertEqual(progress["boxes"], {"Capital of France?": 2, "Capital of Japan?": 1})
        self.assertIn("Done: 1 of 2 correct.", told)

    def test_only_due_cards_are_asked(self) -> None:
        ask, tell, told = fake_io(["Paris"])
        start = {"session": 2, "boxes": {"Capital of France?": 1, "Capital of Japan?": 2}}
        progress = flashcards.run_session(DECK, start, ask, tell)
        self.assertEqual(progress["session"], 3)
        self.assertIn("Session 3: 1 of 2 cards due.", told)

    def test_new_cards_start_in_box_1_and_removed_cards_are_dropped(self) -> None:
        ask, tell, _ = fake_io(["Paris", "Tokyo"])
        start = {"session": 0, "boxes": {"Old question?": 4}}
        progress = flashcards.run_session(DECK, start, ask, tell)
        self.assertEqual(set(progress["boxes"]), {"Capital of France?", "Capital of Japan?"})

    def test_stopping_early_keeps_answered_progress(self) -> None:
        answers = iter(["Paris"])

        def ask(prompt):
            try:
                return next(answers)
            except StopIteration:
                raise EOFError from None

        told = []
        progress = flashcards.run_session(DECK, {"session": 0, "boxes": {}}, ask, told.append)
        self.assertEqual(progress["session"], 1)
        self.assertEqual(progress["boxes"],
                         {"Capital of France?": 2, "Capital of Japan?": 1})
        self.assertTrue(any("Stopped early" in line for line in told))

    def test_ctrl_c_keeps_answered_progress(self) -> None:
        answers = iter(["Paris"])

        def ask(prompt):
            try:
                return next(answers)
            except StopIteration:
                raise KeyboardInterrupt from None

        told = []
        progress = flashcards.run_session(DECK, {"session": 0, "boxes": {}}, ask, told.append)
        self.assertEqual(progress["session"], 1)
        self.assertEqual(progress["boxes"],
                         {"Capital of France?": 2, "Capital of Japan?": 1})
        self.assertTrue(any("Stopped early" in line for line in told))


class FileTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def write(self, name: str, text: str) -> Path:
        path = self.folder / name
        path.write_text(text, encoding="utf-8")
        return path

    def test_saving_and_loading_progress(self) -> None:
        path = self.folder / "progress.json"
        progress = {"session": 3, "boxes": {"Capital of France?": 2}}
        flashcards.save_progress(path, progress)
        self.assertEqual(flashcards.load_progress(path), progress)

    def test_missing_progress_file_means_no_sessions_yet(self) -> None:
        path = self.folder / "progress.json"
        self.assertEqual(flashcards.load_progress(path), {"session": 0, "boxes": {}})

    def test_missing_deck_file_is_an_error(self) -> None:
        with self.assertRaisesRegex(ValueError, "deck file not found"):
            flashcards.load_deck(self.folder / "nope.json")

    def test_wrong_files_are_errors(self) -> None:
        bad_decks = ["not json", "[]", '[{"question": "Q?"}]', '[{"question": "", "answer": "A"}]',
                     '[{"question": "Q?", "answer": "A"}, {"question": "Q?", "answer": "B"}]']
        for text in bad_decks:
            with self.subTest(deck=text):
                with self.assertRaises(ValueError):
                    flashcards.load_deck(self.write("deck.json", text))
        bad_progress = ["not json", "[]", '{"session": -1, "boxes": {}}',
                        '{"session": 1, "boxes": {"Q?": 6}}', '{"session": 1}']
        for text in bad_progress:
            with self.subTest(progress=text):
                with self.assertRaises(ValueError):
                    flashcards.load_progress(self.write("progress.json", text))

    def test_a_non_ascii_deck_round_trips(self) -> None:
        deck = [{"question": "বাংলাদেশের রাজধানী কোথায়?", "answer": "ঢাকা"}]
        path = self.write("deck.json", json.dumps(deck, ensure_ascii=False))
        self.assertEqual(flashcards.load_deck(path), deck)
        progress_path = self.folder / "progress.json"
        flashcards.save_progress(progress_path, {"session": 1, "boxes": {"ঢাকা?": 2}})
        self.assertIn("ঢাকা?", progress_path.read_text(encoding="utf-8"))
        self.assertEqual(flashcards.load_progress(progress_path)["boxes"], {"ঢাকা?": 2})

    def test_the_example_deck_is_valid_and_has_at_least_8_cards(self) -> None:
        deck = flashcards.load_deck(Path(__file__).parent / "deck.example.json")
        self.assertGreaterEqual(len(deck), 8)


class CommandLineTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.deck = Path(self.tmp.name) / "deck.json"
        self.deck.write_text(json.dumps(DECK), encoding="utf-8")
        self.progress = Path(self.tmp.name) / "progress.json"

    def run_cli(self, answers, deck=None) -> tuple[int, str]:
        ask, tell, told = fake_io(answers)
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code = flashcards.main(
                ["--deck", str(deck or self.deck), "--progress", str(self.progress)], ask, tell)
        return code, err.getvalue()

    def test_progress_is_saved_between_runs(self) -> None:
        self.assertEqual(self.run_cli(["Paris", "Tokyo"])[0], 0)
        saved = json.loads(self.progress.read_text(encoding="utf-8"))
        self.assertEqual(saved, {"session": 1, "boxes": {
            "Capital of France?": 2, "Capital of Japan?": 2}})

    def test_ctrl_c_saves_progress_file(self) -> None:
        answers = iter(["Paris"])

        def ask(prompt):
            try:
                return next(answers)
            except StopIteration:
                raise KeyboardInterrupt from None

        code = flashcards.main(
            ["--deck", str(self.deck), "--progress", str(self.progress)], ask, lambda line: None)
        self.assertEqual(code, 0)
        saved = json.loads(self.progress.read_text(encoding="utf-8"))
        self.assertEqual(saved, {"session": 1, "boxes": {
            "Capital of France?": 2, "Capital of Japan?": 1}})

    def test_a_missing_deck_exits_2_and_writes_nothing(self) -> None:
        code, err = self.run_cli([], deck=Path(self.tmp.name) / "nope.json")
        self.assertEqual(code, 2)
        self.assertIn("deck file not found", err)
        self.assertFalse(self.progress.exists())

    def test_a_corrupt_progress_file_is_not_overwritten(self) -> None:
        self.progress.write_text("not json", encoding="utf-8")
        code, err = self.run_cli(["Paris", "Tokyo"])
        self.assertEqual(code, 2)
        self.assertIn("not valid JSON", err)
        self.assertEqual(self.progress.read_text(encoding="utf-8"), "not json")

    def test_boxes_shows_all_five_boxes_and_singular_plural(self) -> None:
        progress = {
            "session": 3,
            "boxes": {"Capital of France?": 2, "Removed question?": 5},
        }
        self.progress.write_text(json.dumps(progress), encoding="utf-8")
        told = []

        def fail_ask(prompt: str) -> str:
            raise AssertionError("ask() should not be called for --boxes")

        code = flashcards.main(
            ["--deck", str(self.deck), "--progress", str(self.progress), "--boxes"],
            fail_ask,
            told.append,
        )
        self.assertEqual(code, 0)
        self.assertEqual(told, [
            "Box 1: 1 card",
            "Box 2: 1 card",
            "Box 3: 0 cards",
            "Box 4: 0 cards",
            "Box 5: 0 cards",
        ])
        self.assertEqual(json.loads(self.progress.read_text(encoding="utf-8")), progress)

    def test_boxes_with_no_progress_file_counts_all_in_box_1_and_writes_nothing(self) -> None:
        told = []
        code = flashcards.main(
            ["--deck", str(self.deck), "--progress", str(self.progress), "--boxes"],
            lambda _: self.fail("ask() should not be called"),
            told.append,
        )
        self.assertEqual(code, 0)
        self.assertEqual(told, [
            "Box 1: 2 cards",
            "Box 2: 0 cards",
            "Box 3: 0 cards",
            "Box 4: 0 cards",
            "Box 5: 0 cards",
        ])
        self.assertFalse(self.progress.exists())

    def test_boxes_exits_2_on_missing_deck_or_corrupt_progress(self) -> None:
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code = flashcards.main(
                ["--deck", str(Path(self.tmp.name) / "nope.json"),
                 "--progress", str(self.progress), "--boxes"],
                lambda _: "",
                lambda _: None,
            )
        self.assertEqual(code, 2)
        self.assertIn("deck file not found", err.getvalue())

        self.progress.write_text("not json", encoding="utf-8")
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code = flashcards.main(
                ["--deck", str(self.deck), "--progress", str(self.progress), "--boxes"],
                lambda _: "",
                lambda _: None,
            )
        self.assertEqual(code, 2)
        self.assertIn("not valid JSON", err.getvalue())


if __name__ == "__main__":
    unittest.main()
