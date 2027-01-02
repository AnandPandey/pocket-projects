# Duplicate file finder

Find files with identical contents in a folder and its subfolders. The program
reports groups of matching files and leaves the files untouched.

## What you learn

- Walk a directory tree with `pathlib`.
- Group paths by file size with `collections.defaultdict`.
- Read files in chunks and calculate a SHA-256 digest with `hashlib`.
- Test a command-line program with `unittest` and temporary directories.

## How to run

From this project folder, pass the path of the folder you want to scan:

```sh
python duplicate_file_finder.py "path/to/folder"
```

## How it works

1. Collect regular files and group their paths by size in bytes.
2. Skip groups of one file. Identical files always have the same size.
3. Read the remaining files in 64 KiB chunks to calculate SHA-256 digests.
   A digest is a fixed-length value calculated from a file's contents.
4. Print the groups with matching sizes and digests. Paths are shown relative
   to the folder being scanned.

## Exercises

- Add a `--summary` flag that prints the number of duplicate groups.
- Add a test for a folder with two separate duplicate groups.