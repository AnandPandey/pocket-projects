# 02 · To-do list

> A to-do list in the terminal that remembers your items between runs.

## What you will learn

- `argparse` with sub-commands (`add`, `list`, `edit`, `done`, `remove`)
- Saving and loading JSON
- Returning an exit code instead of crashing on bad input

## Run it

```bash
python todo_cli.py add "buy milk"
python todo_cli.py add "call Asha"
python todo_cli.py done 1
python todo_cli.py list
```

```text
1. [x] buy milk
2. [ ] call Asha
```

To hide completed items, run:

```bash
python todo_cli.py list --open
```

```text
2. [ ] call Asha
```

The numbers stay the same, so `done 2` still marks "call Asha" as done.
If all items are done, `list --open` prints `Nothing left to do.`

Use `edit NUMBER "new text"` to change an item's text and keep its completion status.

```bash
python todo_cli.py edit 2 "call Ravi"
```

```text
1. [x] buy milk
2. [ ] call Ravi
```

The list is saved in `todo.json` in the current folder. Use `--file` for another file:

```bash
python todo_cli.py --file work.json add "send report"
```

## How it works

The `list` command only reads the file. Other commands save their changes before printing the list.
Use the number shown by `list` for `edit`, `done` and `remove`. Numbers start at 1.
Both `add` and `edit` trim leading and trailing whitespace. A blank item or an out-of-range
number prints an error and exits with code 2 without changing the file.

## Test it

```bash
python -m unittest
```

## Exercises

1. Add a `reopen NUMBER` command that marks a completed item as open again.
