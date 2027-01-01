"""Split shared expenses and say who should pay whom.

    python expense_splitter.py Asha:1200.50 Ravi:300 Mira:0

Each argument is NAME:AMOUNT, the amount that person paid. Everyone owes an equal share.
Money is counted in whole cents so that no amount is lost to floating-point rounding.
"""

from __future__ import annotations

import sys
from decimal import Decimal, InvalidOperation

MAX_AMOUNT = 1_000_000_000_000


def to_cents(amount: str) -> int:
    """Turn an amount from 0 through MAX_AMOUNT into whole cents, e.g. '12.5' into 1250."""
    try:
        value = Decimal(amount)
    except InvalidOperation:
        raise ValueError(f"{amount!r} is not an amount") from None
    if not value.is_finite():
        raise ValueError(f"{amount!r} must be finite")
    if value > MAX_AMOUNT:
        raise ValueError(f"{amount!r} exceeds the limit of {MAX_AMOUNT}")
    if value < 0 or value != value.quantize(Decimal("0.01")):
        raise ValueError(f"{amount!r} must be 0 or more, with at most 2 decimals")
    return int(value * 100)


def shares(paid: dict[str, int]) -> dict[str, int]:
    """Return each person's equal share in cents, ordered by name.

    When the total does not divide exactly, the first people by name carry
    one extra cent each so the shares always add up to the total.
    """
    if not paid:
        raise ValueError("at least one person is needed")
    names = sorted(paid, key=str.casefold)
    base, extra = divmod(sum(paid.values()), len(names))
    return {name: base + (1 if index < extra else 0) for index, name in enumerate(names)}


def settle(paid: dict[str, int]) -> list[tuple[str, str, int]]:
    """Return (who pays, who receives, cents) payments that make everyone even.

    The total is split equally. When it does not divide exactly, the first people by name
    carry the extra cent each, so the shares always add up to the total.
    """
    person_shares = shares(paid)
    net = {  # positive: is owed money, negative: owes money
        name: paid[name] - share for name, share in person_shares.items()
    }
    owed = sorted(((amount, name) for name, amount in net.items() if amount > 0), reverse=True)
    owing = sorted((amount, name) for name, amount in net.items() if amount < 0)

    payments: list[tuple[str, str, int]] = []
    while owed and owing:
        credit, creditor = owed.pop(0)
        debt, debtor = owing.pop(0)
        amount = min(credit, -debt)
        payments.append((debtor, creditor, amount))
        if credit > amount:
            owed.insert(0, (credit - amount, creditor))
            owed.sort(reverse=True)
        if -debt > amount:
            owing.insert(0, (debt + amount, debtor))
            owing.sort()
    return payments


def parse(arguments: list[str]) -> dict[str, int]:
    paid: dict[str, int] = {}
    seen: set[str] = set()
    for argument in arguments:
        name, separator, amount = argument.rpartition(":")
        if not separator or not name.strip():
            raise ValueError(f"{argument!r} should look like NAME:AMOUNT")
        name = name.strip()
        key = name.casefold()
        if key in seen:
            raise ValueError(f"{name!r} is listed twice")
        seen.add(key)
        paid[name] = to_cents(amount)
    return paid


def money(cents: int) -> str:
    return f"{cents // 100}.{cents % 100:02d}"


def format_summary(paid: dict[str, int], person_shares: dict[str, int]) -> list[str]:
    """Format aligned paid, share and total lines before the settlement payments."""
    total = sum(paid.values())
    name_width = max(len(name) for name in person_shares)
    paid_width = max(len(money(total)), *(len(money(amount)) for amount in paid.values()))
    share_width = max(len(money(share)) for share in person_shares.values())
    lines = [
        f"{name:<{name_width}}  paid {money(paid[name]):>{paid_width}}  "
        f"share {money(person_shares[name]):>{share_width}}"
        for name in person_shares
    ]
    total_label = f"{'Total':<{name_width + 6}}"
    lines.append(f"{total_label} {money(total):>{paid_width}}")
    return lines


def main(argv: list[str] | None = None) -> int:
    arguments = sys.argv[1:] if argv is None else argv
    show_summary = False
    while arguments and arguments[0] == "--summary":
        show_summary = True
        arguments = arguments[1:]
    try:
        paid = parse(arguments)
        payments = settle(paid)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    if show_summary:
        for line in format_summary(paid, shares(paid)):
            print(line)
    if not payments:
        print("Everyone is already even.")
    for debtor, creditor, cents in payments:
        print(f"{debtor} pays {creditor} {money(cents)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
