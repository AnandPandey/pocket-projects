# 07 · Maze solver

> Find the shortest path through a maze from `S` to `E` using breadth-first search.

## What you will learn

- Breadth-first search (BFS) with `collections.deque`
- Representing a 2D grid and normalizing ragged lines
- Reconstructing a shortest path from a `parent` dictionary

## Run it

Create a text file `maze.txt` (or pipe the maze via standard input), where `#` is a wall,
space is open, `S` is the start and `E` is the exit:

```bash
python maze_solver.py maze.txt
```

For this `maze.txt`:

```text
#######
#S#   #
# # # #
#   #E#
#######
```

The output is:

```text
#######
#S#...#
#.#.#.#
#...#E#
#######
Steps: 10
```

## How it works

1. `parse_maze` pads shorter lines with `#` so the grid is rectangular, checks that every
   character is `#`, space, `S` or `E`, and ensures there is exactly one `S` and one `E`.
2. `solve_maze` runs breadth-first search from `S`, exploring all cells 1 step away, then
   2 steps away, and so on. Because it visits cells in order of distance, the first time it
   reaches `E` is guaranteed to be a shortest path.
3. When several paths are equally short, the solver always chooses the same one because
   neighbors are checked in a fixed order: **up, down, left, right**.
4. `format_solution` walks backwards through `parent` from `E` to `S`, marks intermediate
   cells with `.`, and prints `Steps: <count>`.

## Test it

```bash
python -m unittest
```

## Exercises

1. Allow diagonal moves as well as up, down, left and right.
2. Add a `--steps-only` option that prints only the step count (or `There is no way out.`).
