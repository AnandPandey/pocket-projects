"""Split shared expenses and say who should pay whom.

    python expense_splitter.py Asha:1200.50 Ravi:300 Mira:0

Each argument is NAME:AMOUNT, the amount that person paid. Everyone owes an equal share.
Money is counted in whole cents so that no amount is lost to floating-point rounding.
"""

from __future__ import annotations

import sys
from decimal import Decimal, InvalidOperation


def to_cents(amount: str) -> int:
    """Turn '12.5' into 1250. Rejects text, negative numbers and sub-cent amounts."""
    try:
        value = Decimal(amount)
    except InvalidOperation:
        raise ValueError(f"{amount!r} is not an amount") from None
    cents = value * 100
    if not value.is_finite() or value < 0 or cents != cents.to_integral_value():
        raise ValueError(f"{amount!r} must be 0 or more, with at most 2 decimals")
    return int(cents)


def settle(paid: dict[str, int]) -> list[tuple[str, str, int]]:
    """Return (who pays, who receives, cents) payments that make everyone even.

    The total is split equally. When it does not divide exactly, the first people by name
    carry the extra cent each, so the shares always add up to the total.
    """
    if not paid:
        raise ValueError("at least one person is needed")
    names = sorted(paid)
    base, extra = divmod(sum(paid.values()), len(names))
    net = {  # positive: is owed money, negative: owes money
        name: paid[name] - (base + (1 if index < extra else 0))
        for index, name in enumerate(names)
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
    for argument in arguments:
        name, separator, amount = argument.rpartition(":")
        if not separator or not name.strip():
            raise ValueError(f"{argument!r} should look like NAME:AMOUNT")
        name = name.strip()
        if name in paid:
            raise ValueError(f"{name!r} is listed twice")
        paid[name] = to_cents(amount)
    return paid


def money(cents: int) -> str:
    return f"{cents // 100}.{cents % 100:02d}"


def main(argv: list[str] | None = None) -> int:
    arguments = sys.argv[1:] if argv is None else argv
    try:
        payments = settle(parse(arguments))
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    if not payments:
        print("Everyone is already even.")
    for debtor, creditor, cents in payments:
        print(f"{debtor} pays {creditor} {money(cents)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
