import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import maze_solver as ms

SAMPLE_MAZE = (
    "#######\n"
    "#S#   #\n"
    "# # # #\n"
    "#   #E#\n"
    "#######\n"
)


class ParseMazeTest(unittest.TestCase):
    def test_parses_sample_maze(self) -> None:
        grid, start, end = ms.parse_maze(SAMPLE_MAZE)
        self.assertEqual((len(grid), len(grid[0])), (5, 7))
        self.assertEqual((start, end), ((1, 1), (3, 5)))

    def test_ragged_lines_pad_missing_cells_as_walls(self) -> None:
        grid, start, end = ms.parse_maze("S \n #E")
        self.assertEqual(grid, [["S", " ", "#"], [" ", "#", "E"]])
        self.assertEqual((start, end), ((0, 0), (1, 2)))

    def test_invalid_mazes_raise_value_error(self) -> None:
        bad_inputs = [
            "",
            "\n\n",
            "###\n#S#\n###",
            "###\n#E#\n###",
            "###\n#SS#\n#E#\n###",
            "###\n#S#\n#EE#\n###",
            "###\n#SX#\n#E#\n###",
        ]
        for text in bad_inputs:
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    ms.parse_maze(text)


class SolveMazeTest(unittest.TestCase):
    def test_shortest_path_in_maze_with_loop(self) -> None:
        maze = (
            "#######\n"
            "#S    #\n"
            "# ### #\n"
            "#   E #\n"
            "#######\n"
        )
        grid, start, end = ms.parse_maze(maze)
        path = ms.solve_maze(grid, start, end)
        self.assertIsNotNone(path)
        assert path is not None
        self.assertEqual(len(path) - 1, 5)

    def test_maze_with_dead_end_avoids_dead_end(self) -> None:
        maze = (
            "#######\n"
            "#S#   #\n"
            "# # # #\n"
            "#   # #\n"
            "###  E#\n"
            "#######\n"
        )
        grid, start, end = ms.parse_maze(maze)
        path = ms.solve_maze(grid, start, end)
        assert path is not None
        self.assertEqual(len(path) - 1, 7)
        self.assertNotIn((1, 3), path)

    def test_equal_length_paths_are_deterministic(self) -> None:
        maze = (
            "####\n"
            "#S #\n"
            "# E#\n"
            "####\n"
        )
        grid, start, end = ms.parse_maze(maze)
        first = ms.solve_maze(grid, start, end)
        second = ms.solve_maze(grid, start, end)
        self.assertEqual(first, second)
        # Up/down before left/right chooses (2, 1) before (1, 2).
        self.assertEqual(first, [(1, 1), (2, 1), (2, 2)])

    def test_unbordered_maze_works(self) -> None:
        grid, start, end = ms.parse_maze("S  \n## \n  E")
        path = ms.solve_maze(grid, start, end)
        assert path is not None
        self.assertEqual(len(path) - 1, 4)


class MainTest(unittest.TestCase):
    def run_main(self, *argv: str, stdin: str = "") -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(ms.sys, "stdin", io.StringIO(stdin)):
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = ms.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def test_solves_sample_maze_from_stdin(self) -> None:
        code, out, err = self.run_main(stdin=SAMPLE_MAZE)
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(
            out.splitlines(),
            [
                "#######",
                "#S#...#",
                "#.#.#.#",
                "#...#E#",
                "#######",
                "Steps: 10",
            ],
        )

    def test_solves_maze_from_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "maze.txt"
            path.write_text(SAMPLE_MAZE, encoding="utf-8")
            code, out, err = self.run_main(str(path))
        self.assertEqual((code, err), (0, ""))
        self.assertTrue(out.endswith("Steps: 10\n"))

    def test_solves_utf8_bom_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "maze_bom.txt"
            path.write_bytes(SAMPLE_MAZE.encode("utf-8-sig"))
            code, out, err = self.run_main(str(path))
        self.assertEqual((code, err), (0, ""))
        self.assertTrue(out.endswith("Steps: 10\n"))

    def test_no_route_exits_1(self) -> None:
        code, out, err = self.run_main(stdin="###\n#S#\n###\n#E#\n###")
        self.assertEqual((code, out.strip(), err), (1, "There is no way out.", ""))

    def test_invalid_maze_exits_2(self) -> None:
        code, out, err = self.run_main(stdin="###\n#S#\n###")
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("error: "))

    def test_unreadable_file_exits_2(self) -> None:
        code, out, err = self.run_main("missing-maze.txt")
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("error: cannot read "))


if __name__ == "__main__":
    unittest.main()
