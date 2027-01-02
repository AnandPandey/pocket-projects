"""A to-do list in the terminal, saved to a JSON file.

    python todo_cli.py add "buy milk"
    python todo_cli.py edit 1 "buy bread"
    python todo_cli.py list
    python todo_cli.py done 1
    python todo_cli.py reopen 1
    python todo_cli.py remove 1

The list lives in todo.json in the current folder. Use --file to pick another one.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

DEFAULT_FILE = "todo.json"


def is_valid(items: object) -> bool:
    """Check for a list of objects with a text "text" and a true/false "done"."""
    return isinstance(items, list) and all(
        isinstance(item, dict)
        and isinstance(item.get("text"), str)
        and isinstance(item.get("done"), bool)
        for item in items
    )


def load(path: Path) -> list[dict]:
    """Read the saved items. A missing file is an empty list, a damaged one a ValueError."""
    message = f"{path} is not a valid to-do list"
    try:
        items = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []
    except OSError as error:
        raise ValueError(f"cannot read {path}") from error
    except ValueError as error:  # invalid JSON, or bytes that are not UTF-8 text
        raise ValueError(message) from error
    if not is_valid(items):
        raise ValueError(message)
    return items


def save(path: Path, items: list[dict]) -> None:
    try:
        path.write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    except OSError as error:
        raise ValueError(f"cannot save {path}") from error


def clean_text(text: str) -> str:
    text = text.strip()
    if not text:
        raise ValueError("a to-do item cannot be empty")
    return text


def add(items: list[dict], text: str) -> None:
    items.append({"text": clean_text(text), "done": False})


def find(items: list[dict], number: int) -> dict:
    """Return the item with this 1-based number, or raise ValueError."""
    if not 1 <= number <= len(items):
        raise ValueError(f"there is no item {number} (the list has {len(items)})")
    return items[number - 1]


def edit(items: list[dict], number: int, text: str) -> None:
    item = find(items, number)
    item["text"] = clean_text(text)


def mark_done(items: list[dict], number: int) -> None:
    find(items, number)["done"] = True


def reopen(items: list[dict], number: int) -> None:
    find(items, number)["done"] = False


def remove(items: list[dict], number: int) -> None:
    find(items, number)
    del items[number - 1]


def format_items(items: list[dict], *, open_only: bool = False) -> str:
    if not items:
        return "Nothing to do."
    # Number the full list first so edit, done, reopen and remove still target the displayed items.
    lines = [
        f"{number}. [{'x' if item['done'] else ' '}] {item['text']}"
        for number, item in enumerate(items, 1)
        if not open_only or not item["done"]
    ]
    return "\n".join(lines) if lines else "Nothing left to do."


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="A to-do list in a JSON file.")
    parser.add_argument("--file", default=DEFAULT_FILE, help="where the list is saved")
    commands = parser.add_subparsers(dest="command", required=True)
    listing = commands.add_parser("list", help="show items")
    listing.add_argument("--open", dest="open_only", action="store_true", help="hide done items")
    commands.add_parser("add", help="add an item").add_argument("text")
    editing = commands.add_parser("edit", help="change the text of an item")
    editing.add_argument("number", type=int)
    editing.add_argument("text")
    commands.add_parser("done", help="mark an item as done").add_argument("number", type=int)
    commands.add_parser("reopen", help="mark a done item as pending").add_argument("number", type=int)
    commands.add_parser("remove", help="delete an item").add_argument("number", type=int)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    path = Path(args.file)
    try:
        items = load(path)
        if args.command == "add":
            add(items, args.text)
        elif args.command == "edit":
            edit(items, args.number, args.text)
        elif args.command == "done":
            mark_done(items, args.number)
        elif args.command == "reopen":
            reopen(items, args.number)
        elif args.command == "remove":
            remove(items, args.number)
        if args.command != "list":
            save(path, items)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(format_items(items, open_only=args.command == "list" and args.open_only))
    return 0


if __name__ == "__main__":
    sys.exit(main())
