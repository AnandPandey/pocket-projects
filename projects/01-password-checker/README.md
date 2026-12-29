# 01 · Password checker

> Score a password from 0 to 5 and get tips for making it stronger.

## What you will learn

- Reading input without echoing it (`getpass`)
- Small pure functions that are easy to test
- Why a password should never be passed as a command-line argument

## Run it

```bash
python password_checker.py
```

Type a password when asked (nothing is shown as you type). You get a score and tips. For
the password `abcdEFGH1jk` the output is:

```text
Score: 3/5 (good)
  - 12 or more characters is much harder to guess.
  - Add a symbol such as ! or #.
```

You can also pipe a password in, which is how the tests run it:

```bash
echo "Tr1cky-Horse-Battery" | python password_checker.py
```

## How it works

`check()` gives one point each for: 8 or more characters, 12 or more characters, mixed
upper and lower case, a digit, and a symbol. A short list of very common passwords always
scores 0, because length and symbols do not help if everyone already guesses it first. A
password that repeats one character, such as `aaaaaaaaaaaa`, also scores 0.

This is a teaching toy. A real checker compares against millions of leaked passwords.

## Test it

```bash
python -m unittest
```

## Exercises

1. Load the common-password list from a text file instead of the set in the code.
2. Add a `--quiet` flag that prints only the score line without the tips.

