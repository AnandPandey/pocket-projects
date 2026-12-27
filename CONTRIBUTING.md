# Contributing to Pocket Projects

Thank you for helping. You need Git and Python 3.10 or newer. There is nothing to install.

## Your first pull request

1. Pick an [open issue](https://github.com/AnandPandey/pocket-projects/issues) (start with `good first issue`).
2. Comment that you want to work on it, and **wait until it is assigned to you**. Ask about
   anything that is unclear before you start.
3. Fork the repository, then clone your fork and make a branch:

   ```bash
   git clone https://github.com/YOUR-USERNAME/pocket-projects.git
   cd pocket-projects
   git switch -c fix/short-description
   ```

4. Make your change and run `python scripts/check.py`.
5. Commit, push, and open a pull request against `main`. Put `Closes #<number>` in the
   description.

## Claiming issues

- Take one issue at a time.
- Open your pull request within 7 days of being assigned. If there is no update for 7 days,
  the issue may be given to someone else. If you need more time, say so on the issue.
- Issues are open to everyone. They are never kept for particular people.
- Do not open a pull request for an issue that is assigned to someone else.

## Rules for code

- **Standard library only.** No `pip install`, no third-party packages.
- **Python 3.10+.** The code must run on Linux, macOS and Windows.
- **Small.** A project's program should stay around 100 lines so it can be read in one sitting.
- **Tested.** Every behaviour has a test (`unittest`). A bug fix starts with a test that fails.
- **Deterministic.** Seed any randomness so tests and README examples never change.
- **Readable.** Lines of 100 characters or less. Explain *why*, not *what*. Define a technical
  term the first time you use it.
- **Honest examples.** Every output shown in a README must be real output of the program.

## Add a new project

A project lives in `projects/NN-short-name/` and contains exactly:

```text
projects/NN-short-name/
├── README.md             what it does, what you learn, how to run it, how it works, exercises
├── short_name.py         the program
└── test_short_name.py    the tests
```

Use the next free number. Add the project to the table in the main `README.md`. Run
`python scripts/check.py`: it fails if a project is missing one of these files, or has
any other file. The one exception is a small example data file that the issue asks for,
such as `deck.example.json` in `05-flashcards`: name it in `ALLOWED_EXTRA_FILES` in
`scripts/check.py`, for that project only. Files a project creates when you run it
(`todo.json`, `deck.json`, `progress.json`) are not source and are ignored.

## Translations

Translated files go in `translations/<language-code>/` and mirror the English path. Read
[docs/TRANSLATING.md](docs/TRANSLATING.md) first. Please translate only into a language you
read and write well. A second reader who knows the language reviews every translation.

## AI-assisted contributions

You may use AI tools. If you do:

- Say so in the pull request description, in plain words.
- Understand every line of your change and be ready to explain it.
- Run `python scripts/check.py` yourself and report what you saw.

Transparency applies to the maintainer too: the first version of this repository was drafted
with an AI assistant and then read, run and edited by the maintainer.

## Winter of Code Social 2026

This project is part of [Winter of Code Social](https://woc.codesocial.tech) (WOCS). Register
there so your merged pull requests earn points.

| Label | Work | Points |
|---|---|---|
| `level 1` | Small and beginner friendly | 2 |
| `level 2` | Moderate: more code or understanding | 5 |
| `level 3` | Large or complex | 11 |

A maintainer adds `wocs` and exactly one level label to your pull request before merging it,
based on the real size of the work. The level cannot change after the merge. Every scored
pull request is reviewed by a human; nothing is merged automatically. If the maintainer knows
the author well, a second reviewer is asked to look at it too.

## Reviews

A pull request is reviewed by hand. If you hear nothing for 5 days, leave one polite comment.
Please do not ping people in other places.

## Be kind

Read the [Code of Conduct](CODE_OF_CONDUCT.md). Ask questions on the issue so others can
learn from the answers.
