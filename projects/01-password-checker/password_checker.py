"""Score a password from 0 to 5 and say what would make it stronger.

    python password_checker.py          asks for a password (typing is hidden)

The password is never taken from a command-line argument: arguments end up in shell
history and in the process list.
"""

from __future__ import annotations

import getpass
import string
import sys

# A tiny sample. Real checkers use lists with millions of leaked passwords.
COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "letmein", "admin",
    "welcome", "iloveyou", "abc123", "111111",
}

RATINGS = ["very weak", "weak", "fair", "good", "strong", "very strong"]


def check(password: str) -> tuple[int, list[str]]:
    """Return (score from 0 to 5, a list of tips for making the password stronger)."""
    if password.lower() in COMMON_PASSWORDS:
        return 0, ["This is one of the most common passwords. Pick something else."]
    # Length points would otherwise reward "aaaaaaaaaaaa".
    if len(set(password)) == 1:
        return 0, ["One repeated character is easy to guess. Use different characters."]

    score = 0
    tips: list[str] = []

    if len(password) >= 8:
        score += 1
    else:
        tips.append("Use at least 8 characters.")
    if len(password) >= 12:
        score += 1
    else:
        tips.append("12 or more characters is much harder to guess.")
    if any(c.islower() for c in password) and any(c.isupper() for c in password):
        score += 1
    else:
        tips.append("Mix upper-case and lower-case letters.")
    if any(c.isdigit() for c in password):
        score += 1
    else:
        tips.append("Add a digit.")
    if any(c in string.punctuation for c in password):
        score += 1
    else:
        tips.append("Add a symbol such as ! or #.")
    return score, tips


def main() -> int:
    if sys.stdin.isatty():
        try:
            password = getpass.getpass("Password to check: ")
        except (KeyboardInterrupt, EOFError):
            print("Cancelled.", file=sys.stderr)
            return 1
    else:
        password = sys.stdin.readline().rstrip("\r\n")
    score, tips = check(password)
    print(f"Score: {score}/5 ({RATINGS[score]})")
    for tip in tips:
        print(f"  - {tip}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
