# Translating Pocket Projects

Thank you for making these projects readable in more languages. The code and the English
docs stay the source of truth. A translation helps people read, so keep it faithful.

## Where files go

Put a translated file in `translations/<language-code>/`, at the same path as the English
file. For example, for Hindi (`hi`):

| English file | Translation |
|---|---|
| `README.md` | `translations/hi/README.md` |
| `projects/01-password-checker/README.md` | `translations/hi/projects/01-password-checker/README.md` |

Use the two-letter code from [ISO 639-1](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes)
(`hi`, `es`, `bn`, `fr`). Add a region only if you need one (`pt-BR`). `python scripts/check.py`
fails if a translated file has no English original at the mirrored path, or if the language
folder is named in another way. Running `python scripts/check.py` also checks that every
relative Markdown link points to an existing file or directory.

## What to translate

- **Translate** the explanations, headings, tips, exercises and error text shown in prose.
- **Keep unchanged:** code blocks, commands, file names, program output and anything inside
  `backticks`. A reader must be able to copy a command and run it.
- **Keep the structure:** the same headings in the same order, so the two versions can be
  compared side by side.
- Start the file with one line that links back to the English original, for example
  `> Translation of [the English version](../../README.md).` Adjust the number of `../` to
  your folder depth.

## Quality

- Translate only into a language you read and write well. Do not paste machine translation
  without reading every line.
- Say in your pull request how you made it (by hand, or with a tool and then checked by you).
- Prefer the words people in your language really use for programming terms. If a term is
  usually left in English (such as `argparse`), leave it and explain it in your language the
  first time.
- A second reader who knows the language reviews each translation before it is merged. If you
  can suggest a reviewer, mention them in the pull request.

## When the English changes

If an English file changes, its translations may need an update. Open an issue or a pull
request that names the changed file.
