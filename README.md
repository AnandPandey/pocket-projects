# Pocket Projects

[![CI](https://github.com/AnandPandey/pocket-projects/actions/workflows/ci.yml/badge.svg)](https://github.com/AnandPandey/pocket-projects/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Small, complete Python programs that you can read in one sitting, run in one command and
change in one afternoon. No installs, no frameworks: just Python 3.10+ and its standard
library.

Each project has a README that explains the idea, a program of about 100 lines, tests, and
two exercises. Pick one, read the code, break it, fix it, extend it.

Found this useful? A ⭐ on the repository helps other beginners find it. Starring is optional.

| # | Project | You will practise |
|---|---------|-------------------|
| 01 | [Password checker](projects/01-password-checker/) | `getpass`, small pure functions, testing |
| 02 | [To-do list](projects/02-todo-cli/) | `argparse` sub-commands, JSON files, exit codes |
| 03 | [Expense splitter](projects/03-expense-splitter/) | `Decimal`, integer money, a greedy algorithm |
| 04 | [Word frequency](projects/04-word-frequency/) | Unicode character categories, `Counter`, files and stdin |
| 05 | [Flashcards](projects/05-flashcards/) | the Leitner system, JSON state, injected input and output |
| 07 | [Maze solver](projects/07-maze-solver/) | breadth-first search (`deque`), 2D grids, shortest paths |
| 08   | [Duplicate file finder](projects/08-duplicate-file-finder/)                                        | recursive directory walks, grouping by size, chunked SHA-256 hashing                                                         |

## Try one

```bash
git clone https://github.com/AnandPandey/pocket-projects.git
cd pocket-projects/projects/03-expense-splitter
python expense_splitter.py Asha:1200.50 Ravi:300 Mira:0
python -m unittest
```

## Contribute

This project takes part in [Winter of Code Social 2026](https://woc.codesocial.tech).
Beginners are welcome. Good ways to help:

- **Fix or improve a project.** Look for issues labelled `good first issue`.
- **Add a new project.** See [CONTRIBUTING.md](CONTRIBUTING.md#add-a-new-project).
- **Translate the docs** into your language. See [docs/TRANSLATING.md](docs/TRANSLATING.md)
  and the issues labelled `translation`.

Read [CONTRIBUTING.md](CONTRIBUTING.md) before you start. In short: comment on an issue,
wait until it is assigned to you, and run `python scripts/check.py` before you open a pull
request.

New to some of the terms used here? See the [glossary](docs/GLOSSARY.md).

## Check everything

```bash
python scripts/check.py
```

This runs every project's tests and the repository checks that CI runs.

## License

MIT. See [LICENSE](LICENSE).
