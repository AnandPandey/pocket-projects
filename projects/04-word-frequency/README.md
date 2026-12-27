# 04 · Word frequency

> Count the words in a text file and show the most common ones.

## What you will learn

- Regular expressions for splitting text into words
- `collections.Counter`
- Reading a file or standard input with the same code

## Run it

```bash
python word_frequency.py notes.txt
python word_frequency.py notes.txt --top 5 --min-length 4
echo "the cat and the hat" | python word_frequency.py
```

```text
the  2
and  1
cat  1
hat  1
```

To skip common words (called stop words), list them in a file, one per line, and pass it with
`--ignore`. Upper and lower case do not matter, and blank lines are skipped. If `stop.txt`
contains `the` and `and`:

```bash
echo "the cat and the hat" | python word_frequency.py --ignore stop.txt
```

```text
cat  1
hat  1
```

If a file uses another encoding instead of UTF-8 (for example Latin-1), pass `--encoding`:

```bash
python word_frequency.py latin.txt --encoding latin-1
```

`--encoding` applies only when reading a file (default: `utf-8`); standard input is not affected.

Hindi words without a vowel sign (matra), such as `और`, can be ignored. Words with one, such as
`का`, cannot be ignored yet: see the known limitation below.

## How it works

`WORD` finds runs of letters, with apostrophes allowed inside a word (`don't`). Everything
is lower-cased before counting. `top` sorts by count and breaks ties alphabetically, so the
output is the same on every run.

## Known limitation: Hindi and other Indic scripts

The word pattern treats a vowel sign (matra) as punctuation, so a Hindi word is cut into
single letters:

```text
>>> WORD.findall("हिंदी भाषा")
['ह', 'द', 'भ', 'ष']
```

Fixing this is a good contribution. See the open issues.

## Test it

```bash
python -m unittest
```

## Exercises

1. Print a simple bar of `#` characters next to each count.
