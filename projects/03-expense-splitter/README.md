# 03 · Expense splitter

> Friends paid for different things. Who should pay whom so everyone ends up even?

## What you will learn

- Why money is counted in whole cents, not floats (`0.1 + 0.2 != 0.3`)
- `Decimal` for parsing amounts safely
- A greedy algorithm: the biggest debtor pays the biggest creditor

## Run it

```bash
python expense_splitter.py Asha:1200.50 Ravi:300 Mira:0
```

```text
Mira pays Asha 500.17
Ravi pays Asha 200.16
```

Each argument is `NAME:AMOUNT`, the amount that person paid. Everyone owes an equal share.

Pass `--summary` before the `NAME:AMOUNT` arguments to print what each person paid, their
share, and the total before the payments:

```bash
python expense_splitter.py --summary Asha:1200.50 Ravi:300 Mira:0
```

```text
Asha  paid 1200.50  share 500.17
Mira  paid    0.00  share 500.17
Ravi  paid  300.00  share 500.16
Total      1500.50
Mira pays Asha 500.17
Ravi pays Asha 200.16
```

## How it works

1. `to_cents` accepts amounts from `0` to `1000000000000` (one trillion) inclusive, with
   at most two decimal places. It converts each amount to whole cents.
2. `settle` finds each person's balance (paid minus their share). When the total does not
   divide evenly, the first people in alphabetical order carry the extra cents, so the
   shares always add up to exactly the total.
3. It then repeatedly matches the person who owes the most with the person who is owed the
   most, which keeps the number of payments small.

## Test it

```bash
python -m unittest
```

## Exercises

1. Add a `--currency` option that is printed after each amount.
2. Allow `NAME:AMOUNT:SHARE` where SHARE says how many shares of the cost that person owes
   (for example, a couple counts as 2).
