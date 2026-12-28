"""Find the shortest path through a maze using breadth-first search (BFS).

    python maze_solver.py maze.txt
    cat maze.txt | python maze_solver.py

Cells: '#' wall, ' ' open, 'S' start, 'E' exit. Marks the path with '.' and prints Steps.
"""

from __future__ import annotations

import argparse
import sys
from collections import deque

DIRS = ((-1, 0), (1, 0), (0, -1), (0, 1))  # up, down, left, right
Point = tuple[int, int]


def parse_maze(text: str) -> tuple[list[list[str]], Point, Point]:
    """Parse maze text into a rectangular grid, padding short lines with walls."""
    lines = text.splitlines()
    if not lines or all(not line for line in lines):
        raise ValueError("maze is empty")
    width = max(len(line) for line in lines)
    grid: list[list[str]] = []
    start: Point | None = None
    end: Point | None = None
    for row_idx, line in enumerate(lines):
        row = list(line.ljust(width, "#"))
        for col_idx, cell in enumerate(row):
            if cell not in ("#", " ", "S", "E"):
                raise ValueError(f"unknown character {cell!r} at row {row_idx + 1}")
            if cell == "S":
                if start is not None:
                    raise ValueError("maze has more than one 'S'")
                start = (row_idx, col_idx)
            elif cell == "E":
                if end is not None:
                    raise ValueError("maze has more than one 'E'")
                end = (row_idx, col_idx)
        grid.append(row)
    if start is None or end is None:
        raise ValueError("maze must contain both 'S' and 'E'")
    return grid, start, end


def solve_maze(grid: list[list[str]], start: Point, end: Point) -> list[Point] | None:
    """Return a shortest path from start to end, or None if unreachable."""
    rows, cols = len(grid), len(grid[0])
    queue: deque[Point] = deque([start])
    parent: dict[Point, Point | None] = {start: None}
    while queue:
        row, col = queue.popleft()
        if (row, col) == end:
            path: list[Point] = []
            cur: Point | None = end
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            return list(reversed(path))
        for dr, dc in DIRS:
            nr, nc = row + dr, col + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in parent:
                if grid[nr][nc] != "#":
                    parent[(nr, nc)] = (row, col)
                    queue.append((nr, nc))
    return None


def format_solution(grid: list[list[str]], path: list[Point]) -> str:
    """Return the solved maze with '.' on intermediate steps and the step count."""
    rendered = [row[:] for row in grid]
    for row, col in path[1:-1]:
        rendered[row][col] = "."
    lines = ["".join(row) for row in rendered]
    lines.append(f"Steps: {len(path) - 1}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Find the shortest path through a maze.")
    parser.add_argument("file", nargs="?", help="maze file to read (default: standard input)")
    args = parser.parse_args(argv)

    if args.file:
        try:
            with open(args.file, encoding="utf-8-sig") as handle:
                text = handle.read()
        except (OSError, UnicodeError) as error:
            detail = error.strerror if isinstance(error, OSError) else "not valid UTF-8 text"
            print(f"error: cannot read {args.file}: {detail}", file=sys.stderr)
            return 2
    else:
        text = sys.stdin.read()

    try:
        grid, start, end = parse_maze(text)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    path = solve_maze(grid, start, end)
    if path is None:
        print("There is no way out.")
        return 1
    print(format_solution(grid, path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
