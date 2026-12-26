#!/usr/bin/env python3
"""Run every check that CI runs. Standard library only.

    python scripts/check.py

1. Every project folder has exactly a README.md, a program and a test file (plus any
   example data file listed in ALLOWED_EXTRA_FILES), and its tests pass.
2. Every Python line is 100 characters or less.
3. Every translated file mirrors an English file, in a folder named with a language code.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECTS = ROOT / "projects"
TRANSLATIONS = ROOT / "translations"
MAX_LINE = 100
LANGUAGE_CODE = re.compile(r"^[a-z]{2,3}(-[A-Z]{2})?$")
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv"}
# A project may ship one small example data file, named here. Anything else
# in a project folder is a problem, so folders stay exactly as documented.
ALLOWED_EXTRA_FILES = {"05-flashcards": {"deck.example.json"}}
# Files a project creates when you run it (also in .gitignore), not source.
RUNTIME_FILES = {"todo.json", "deck.json", "progress.json"}
# Files macOS and Windows leave behind (also in .gitignore), not source.
OS_FILES = {".DS_Store", "Thumbs.db"}


def project_folders() -> list[Path]:
    return sorted(p for p in PROJECTS.iterdir() if p.is_dir() and p.name[:2].isdigit())


def check_projects() -> list[str]:
    problems: list[str] = []
    folders = project_folders()
    if not folders:
        problems.append("projects/ has no project folders")
    for folder in folders:
        name = folder.relative_to(ROOT).as_posix()
        tests = sorted(folder.glob("test_*.py"))
        programs = [p for p in folder.glob("*.py") if not p.name.startswith("test_")]
        if not (folder / "README.md").is_file():
            problems.append(f"{name}: README.md is missing")
        if not programs:
            problems.append(f"{name}: no program (a .py file that is not a test)")
        if len(programs) > 1:
            problems.append(f"{name}: exactly one program file, found {len(programs)}")
        if not tests:
            problems.append(f"{name}: no test file (test_*.py)")
        if len(tests) > 1:
            problems.append(f"{name}: exactly one test file, found {len(tests)}")
        allowed = {"README.md"} | {p.name for p in programs + tests}
        allowed |= ALLOWED_EXTRA_FILES.get(folder.name, set())
        files = {p.name for p in folder.iterdir() if p.is_file()} - RUNTIME_FILES - OS_FILES
        for extra in sorted(files - allowed):
            problems.append(f"{name}: unexpected file {extra} (see CONTRIBUTING.md)")
        if tests:
            result = subprocess.run(
                [sys.executable, "-m", "unittest"], cwd=folder,
                capture_output=True, text=True, timeout=120,
            )
            if result.returncode != 0:
                problems.append(f"{name}: tests failed\n{result.stdout}{result.stderr}")
    return problems


def python_files() -> list[Path]:
    return sorted(
        p for p in ROOT.rglob("*.py") if not SKIP_DIRS.intersection(p.relative_to(ROOT).parts)
    )


def check_line_length() -> list[str]:
    problems: list[str] = []
    for path in python_files():
        text = path.read_text(encoding="utf-8")
        for number, line in enumerate(text.splitlines(), 1):
            if len(line) > MAX_LINE:
                problems.append(f"{path.relative_to(ROOT).as_posix()}:{number}: "
                                f"{len(line)} characters (limit {MAX_LINE})")
    return problems


def check_translations() -> list[str]:
    problems: list[str] = []
    if not TRANSLATIONS.is_dir():
        return problems
    for language in sorted(p for p in TRANSLATIONS.iterdir() if p.is_dir()):
        if not LANGUAGE_CODE.match(language.name):
            problems.append(f"translations/{language.name}: folder name must be a language "
                            "code such as hi, es or pt-BR")
            continue
        for path in sorted(p for p in language.rglob("*") if p.is_file()):
            relative = path.relative_to(language)
            if not (ROOT / relative).is_file():
                problems.append(f"translations/{language.name}/{relative.as_posix()}: "
                                f"there is no English file {relative.as_posix()}")
    return problems


def main() -> int:
    checks = [
        ("projects", check_projects),
        ("line length", check_line_length),
        ("translations", check_translations),
    ]
    failed = False
    for title, check in checks:
        problems = check()
        print(f"{'FAIL' if problems else 'ok  '} {title}")
        for problem in problems:
            print(f"  - {problem}")
        failed = failed or bool(problems)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
