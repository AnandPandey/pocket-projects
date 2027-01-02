import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("duplicate_file_finder.py").resolve()


def run_cli(folder: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), str(folder)],
        capture_output=True,
        text=True,
        timeout=10,
    )


class DuplicateFileFinderTests(unittest.TestCase):
    def test_reports_nested_duplicates_and_preserves_files(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            nested = folder / "nested"
            nested.mkdir()

            content = b"a" * (64 * 1024 + 1)
            files = {
                folder / "first.bin": content,
                nested / "copy.bin": content,
                folder / "same-size.bin": content[:-1] + b"b",
                folder / "short.bin": b"short",
            }
            for path, data in files.items():
                path.write_bytes(data)

            result = run_cli(folder)

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(
                result.stdout.splitlines(),
                ["Duplicate group 1:", "  first.bin", f"  {Path('nested', 'copy.bin')}"],
            )
            for path, data in files.items():
                self.assertEqual(path.read_bytes(), data)

    def test_reports_no_duplicates_in_an_empty_folder(self):
        with tempfile.TemporaryDirectory() as directory:
            result = run_cli(Path(directory))

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "No duplicate files found.")
    def test_skips_symlinks_to_regular_files(self):
            with tempfile.TemporaryDirectory() as directory:
                folder = Path(directory)
                source = folder / "original.txt"
                source.write_bytes(b"one file")
                try:
                    (folder / "alias.txt").symlink_to(source)
                except (OSError, NotImplementedError) as error:
                    self.skipTest(f"Cannot create symlinks: {error}")

                result = run_cli(folder)

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), "No duplicate files found.")
    def test_rejects_a_missing_folder(self):
        with tempfile.TemporaryDirectory() as directory:
            result = run_cli(Path(directory) / "missing")

        self.assertEqual(result.returncode, 2)
        self.assertIn("not a directory", result.stderr)
