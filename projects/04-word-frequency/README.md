# 04 · Word frequency

> Count the words in a text file and show the most common ones.

## What you will learn

- Using Unicode character categories to find words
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

## How it works

A word starts with a letter. A combining mark is a character that modifies a letter,
such as a vowel sign in Hindi. The counter keeps these marks with the word, so you
can also put words such as `का` in your ignore file.

```bash
echo "हिंदी भाषा हिंदी" | python word_frequency.py
```

```text
हिंदी  2
भाषा   1
```

Straight apostrophes can join letters inside a word (`don't`), and curly apostrophes (`’`) inside words or in the `--ignore` file are treated as straight apostrophes. Digits, underscores
and other punctuation separate words. The counter converts words to lower case.
`top` sorts by count and breaks ties alphabetically.

## Test it

```bash
python -m unittest
```

## Exercises

1. Print a simple bar of `#` characters next to each count.
