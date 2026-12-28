"""Count how often each word appears in a text.

    python word_frequency.py notes.txt
    python word_frequency.py notes.txt --top 5 --min-length 4
    python word_frequency.py notes.txt --ignore stop.txt
    echo "the cat and the hat" | python word_frequency.py

Words are compared in lower case. With no file name the text is read from standard input.
"""

from __future__ import annotations

import argparse
import sys
import unicodedata
from collections import Counter
from typing import Collection, Iterable


def iter_words(text: str) -> Iterable[str]:
    """Keep combining marks such as vowel signs with the letters they modify."""
    word = []
    for i, char in enumerate(text):
        if char.isalpha() or (word and unicodedata.category(char).startswith("M")):
            word.append(char)
        elif char in ("'", "\u2019") and word and i + 1 < len(text) and text[i + 1].isalpha():
            word.append("'")
        elif word:
            yield "".join(word)
            word.clear()
    if word:
        yield "".join(word)


def count_words(text: str, min_length: int = 1, ignored: Collection[str] = ()) -> Counter:
    """Count the words of `text` in lower case.

    Words shorter than `min_length` and the lower-case words in `ignored` are skipped.
    """
    words = (word.lower() for word in iter_words(text))
    return Counter(word for word in words if len(word) >= min_length and word not in ignored)


def read_ignore_file(path: str) -> set[str]:
    """Read the words to skip, one per line, in lower case."""
    # "utf-8-sig" is UTF-8 that also accepts the invisible mark some Windows editors put first.
    with open(path, encoding="utf-8-sig") as handle:
        return {line.strip().lower().replace("\u2019","'") for line in handle if line.strip()}


def top(counts: Counter, number: int) -> list[tuple[str, int]]:
    """The `number` most common words. Ties are listed alphabetically."""
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:number]


def format_table(rows: Iterable[tuple[str, int]]) -> str:
    rows = list(rows)
    if not rows:
        return "No words found."
    width = max(len(word) for word, _ in rows)
    return "\n".join(f"{word:<{width}}  {count}" for word, count in rows)


def positive_int(text: str) -> int:
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError("must be 1 or more")
    return value


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Count the words in a text.")
    parser.add_argument("file", nargs="?", help="text file to read (default: standard input)")
    parser.add_argument("--top", type=positive_int, default=10, help="how many words to show")
    parser.add_argument("--min-length", type=positive_int, default=1,
                        help="ignore words shorter than this")
    parser.add_argument("--ignore", metavar="FILE",
                        help="skip the words listed in this file, one per line")
    parser.add_argument("--encoding", metavar="NAME", default="utf-8",
                        help="text encoding of FILE (default: utf-8)")
    args = parser.parse_args(argv)

    ignored: set[str] = set()
    if args.ignore:
        try:
            ignored = read_ignore_file(args.ignore)
        except (OSError, UnicodeDecodeError) as error:
            reason = error.strerror if isinstance(error, OSError) else "not UTF-8 text"
            print(f"error: cannot read {args.ignore}: {reason}", file=sys.stderr)
            return 2

    if args.file:
        try:
            with open(args.file, encoding=args.encoding) as handle:
                text = handle.read()
        except OSError as error:
            print(f"error: cannot read {args.file}: {error.strerror}", file=sys.stderr)
            return 2
        except UnicodeError:
            print(f"error: cannot read {args.file}: not valid {args.encoding} text",
                  file=sys.stderr)
            return 2
        except LookupError:
            print(f"error: unknown encoding {args.encoding!r}", file=sys.stderr)
            return 2
    else:
        text = sys.stdin.read()
    print(format_table(top(count_words(text, args.min_length, ignored), args.top)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
