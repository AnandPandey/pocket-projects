"""Flashcards in the terminal, using the Leitner box system.

    python flashcards.py
    python flashcards.py --deck my-deck.json --progress my-progress.json

Cards you answer correctly move to a box that is shown less often. Cards you
miss go back to box 1. Progress is saved between runs, keyed by question text.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Callable
from pathlib import Path

MAX_BOX = 5


def is_due(box: int, session: int) -> bool:
    """Box 1 is due every session, box 2 every 2nd, up to box 5 every 16th."""
    return session % 2 ** (box - 1) == 0


def due_cards(deck: list[dict], boxes: dict[str, int], session: int) -> list[dict]:
    """Cards due this session. A card with no saved box starts in box 1."""
    return [card for card in deck if is_due(boxes.get(card["question"], 1), session)]


def move(box: int, correct: bool) -> int:
    """A right answer moves up one box (never past 5), a wrong one resets."""
    return min(MAX_BOX, box + 1) if correct else 1


def is_correct(given: str, answer: str) -> bool:
    """Compare ignoring case and surrounding spaces."""
    return given.strip().casefold() == answer.strip().casefold()


def load_deck(path: Path) -> list[dict]:
    """Read and check a deck file. Raise ValueError with a plain reason."""
    try:
        deck = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ValueError(f"deck file not found: {path}") from None
    except json.JSONDecodeError as error:
        raise ValueError(f"deck file is not valid JSON: {path} ({error.msg})") from None
    if not isinstance(deck, list) or not deck:
        raise ValueError("a deck is a JSON list with at least one card")
    seen = set()
    for card in deck:
        if not isinstance(card, dict) or not all(
            isinstance(card.get(key), str) and card[key].strip()
            for key in ("question", "answer")
        ):
            raise ValueError('every card needs a non-empty "question" and "answer"')
        if card["question"] in seen:
            raise ValueError(f"duplicate question in deck: {card['question']}")
        seen.add(card["question"])
    return deck


def load_progress(path: Path) -> dict:
    """Read saved progress. A missing file means no sessions yet."""
    if not path.exists():
        return {"session": 0, "boxes": {}}
    try:
        progress = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError(f"progress file is not valid JSON: {path} ({error.msg})") from None
    if not isinstance(progress, dict):
        raise ValueError(f"progress file has the wrong shape: {path}")
    session, boxes = progress.get("session"), progress.get("boxes")
    if type(session) is not int or session < 0 or not isinstance(boxes, dict) or not all(
            type(box) is int and 1 <= box <= MAX_BOX for box in boxes.values()):
        raise ValueError(f"progress file has the wrong shape: {path}")
    return progress


def save_progress(path: Path, progress: dict) -> None:
    text = json.dumps(progress, indent=2, ensure_ascii=False) + "\n"
    path.write_text(text, encoding="utf-8")


def run_session(deck: list[dict], progress: dict,
                ask: Callable[[str], str], tell: Callable[[str], None]) -> dict:
    """Run one session and return the new progress. ask and tell do the I/O.

    The session number goes up by one at the start of every run, so box
    intervals count runs, never dates. Boxes for questions that left the
    deck are dropped; new questions start in box 1.
    """
    session = progress["session"] + 1
    boxes = {card["question"]: progress["boxes"].get(card["question"], 1) for card in deck}
    due = due_cards(deck, boxes, session)
    tell(f"Session {session}: {len(due)} of {len(deck)} cards due.")
    right = asked = 0
    for card in due:
        tell(f"Q: {card['question']}")
        try:
            given = ask("Your answer: ")
        except (EOFError, KeyboardInterrupt):
            tell("Stopped early. Progress for answered cards is saved.")
            break
        asked += 1
        correct = is_correct(given, card["answer"])
        boxes[card["question"]] = move(boxes[card["question"]], correct)
        if correct:
            right += 1
            tell(f"Correct. Card moves to box {boxes[card['question']]}.")
        else:
            tell(f"Not quite. The answer is {card['answer']}. Card goes back to box 1.")
    if asked:
        tell(f"Done: {right} of {asked} correct.")
    return {"session": session, "boxes": boxes}


def box_counts(deck: list[dict], boxes: dict[str, int]) -> list[int]:
    """Count deck cards in boxes 1..MAX_BOX. Unsaved cards start in box 1."""
    counts = [0] * MAX_BOX
    for card in deck:
        counts[boxes.get(card["question"], 1) - 1] += 1
    return counts


def show_boxes(deck: list[dict], boxes: dict[str, int], tell: Callable[[str], None]) -> None:
    """Print how many cards of the deck sit in each Leitner box."""
    for box, count in enumerate(box_counts(deck, boxes), start=1):
        word = "card" if count == 1 else "cards"
        tell(f"Box {box}: {count} {word}")


def main(argv: list[str] | None = None,
         ask: Callable[[str], str] = input,
         tell: Callable[[str], None] = print) -> int:
    parser = argparse.ArgumentParser(description="Leitner flashcards in the terminal.")
    parser.add_argument("--deck", default="deck.example.json", help="deck JSON file")
    parser.add_argument("--progress", default="progress.json", help="progress JSON file")
    parser.add_argument("--boxes", action="store_true", help="show card counts per box and exit")
    args = parser.parse_args(argv)
    try:
        deck = load_deck(Path(args.deck))
        progress = load_progress(Path(args.progress))
        if args.boxes:
            show_boxes(deck, progress["boxes"], tell)
        else:
            save_progress(Path(args.progress), run_session(deck, progress, ask, tell))
    except (ValueError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
