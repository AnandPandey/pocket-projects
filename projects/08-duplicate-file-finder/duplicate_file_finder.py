import argparse
import hashlib
from collections import defaultdict
from pathlib import Path
from stat import S_ISREG


CHUNK_SIZE = 64 * 1024


def group_by_size(folder: Path) -> dict[int, list[Path]]:
    """Group regular files under folder by size in bytes."""
    by_size: defaultdict[int, list[Path]] = defaultdict(list)
    for path in folder.rglob("*"):
        info = path.stat(follow_symlinks=False)
        if S_ISREG(info.st_mode):
            by_size[info.st_size].append(path)
    return dict(by_size)


def file_digest(path: Path) -> str:
    """Read a file in chunks and return its SHA-256 digest."""
    digest = hashlib.sha256()
    with path.open("rb") as source:
        while chunk := source.read(CHUNK_SIZE):
            digest.update(chunk)
    return digest.hexdigest()


def find_duplicates(folder: Path) -> list[list[Path]]:
    """Return groups of files with matching sizes and digests."""
    duplicates = []
    for paths in group_by_size(folder).values():
        # A file with a unique size cannot have a duplicate.
        if len(paths) < 2:
            continue
        by_digest: defaultdict[str, list[Path]] = defaultdict(list)
        for path in paths:
            by_digest[file_digest(path)].append(path)
        duplicates.extend(sorted(group) for group in by_digest.values() if len(group) > 1)
    return sorted(duplicates)


def main() -> int:
    parser = argparse.ArgumentParser(description="Find duplicate files in a folder.")
    parser.add_argument("folder", type=Path, help="folder to scan recursively")
    folder = parser.parse_args().folder

    try:
        if not folder.is_dir():
            parser.error(f"not a directory: {folder}")
        duplicates = find_duplicates(folder)
    except OSError as error:
        parser.exit(1, f"Could not scan files: {error}\n")

    if not duplicates:
        print("No duplicate files found.")
    for number, group in enumerate(duplicates, start=1):
        print(f"Duplicate group {number}:")
        for path in group:
            print(f"  {path.relative_to(folder)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
