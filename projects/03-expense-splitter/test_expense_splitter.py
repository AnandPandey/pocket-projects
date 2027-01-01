import contextlib
import io
import unittest

import expense_splitter as es


class ToCentsTest(unittest.TestCase):
    def test_valid_amounts(self) -> None:
        self.assertEqual(es.to_cents("12.5"), 1250)
        self.assertEqual(es.to_cents("0"), 0)
        self.assertEqual(es.to_cents("0.07"), 7)
        self.assertEqual(es.to_cents("100"), 10000)
        self.assertEqual(es.to_cents("1000000000000"), 100_000_000_000_000)

    def test_invalid_amounts(self) -> None:
        for text in ("abc", "", "-5", "1.234", "nan", "inf", "-1e999999", "1e-9999999"):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    es.to_cents(text)

    def test_negative_amount_message_says_zero_is_allowed(self) -> None:
        with self.assertRaises(ValueError) as caught:
            es.to_cents("-5")
        self.assertEqual(str(caught.exception), "'-5' must be 0 or more, with at most 2 decimals")


class SettleTest(unittest.TestCase):
    def test_two_people_one_payer(self) -> None:
        self.assertEqual(es.settle({"Asha": 1000, "Ravi": 0}), [("Ravi", "Asha", 500)])

    def test_everyone_paid_the_same_means_no_payments(self) -> None:
        self.assertEqual(es.settle({"A": 500, "B": 500, "C": 500}), [])

    def test_a_single_person_owes_nothing(self) -> None:
        self.assertEqual(es.settle({"Asha": 999}), [])

    def test_payments_always_make_everyone_even(self) -> None:
        paid = {"Asha": 12050, "Ravi": 3000, "Mira": 0, "Kabir": 777}
        payments = es.settle(paid)
        balance = dict(paid)
        for debtor, creditor, cents in payments:
            self.assertGreater(cents, 0)
            balance[debtor] += cents
            balance[creditor] -= cents
        total = sum(paid.values())
        base, extra = divmod(total, len(paid))
        shares = sorted(base + (1 if i < extra else 0) for i in range(len(paid)))
        self.assertEqual(sorted(balance.values()), shares)

    def test_extra_cents_go_to_the_first_names_alphabetically(self) -> None:
        # 100 cents between 3 people: shares are 34, 33, 33 for A, B, C.
        self.assertEqual(es.settle({"A": 100, "B": 0, "C": 0}), [("B", "A", 33), ("C", "A", 33)])

    def test_no_people_is_an_error(self) -> None:
        with self.assertRaises(ValueError):
            es.settle({})

    def test_shares_split_uneven_total_and_add_up(self) -> None:
        paid = {"Asha": 120050, "Ravi": 30000, "Mira": 0}
        result = es.shares(paid)
        self.assertEqual(result, {"Asha": 50017, "Mira": 50017, "Ravi": 50016})
        self.assertEqual(sum(result.values()), sum(paid.values()))

    def test_shares_no_people_is_an_error(self) -> None:
        with self.assertRaises(ValueError):
            es.shares({})
    
    def test_shares_sort_case_insensitively(self) -> None:
        self.assertEqual(
            list(es.shares({"Zoya": 0, "bob": 0, "Asha": 100}).items()),
            [("Asha", 34), ("bob", 33), ("Zoya", 33)],
        )


class ParseTest(unittest.TestCase):
    def test_parses_name_and_amount(self) -> None:
        self.assertEqual(es.parse(["Asha:12.50", "Ravi:3"]), {"Asha": 1250, "Ravi": 300})

    def test_a_name_may_contain_a_colon(self) -> None:
        self.assertEqual(es.parse(["a:b:5"]), {"a:b": 500})

    def test_bad_arguments(self) -> None:
        for arguments in (
            ["Asha"],
            [":5"],
            ["Asha:5", "Asha:6"],
            ["Asha:100", "asha:50"],
            ["Asha:x"],
        ):
            with self.subTest(arguments=arguments):
                with self.assertRaises(ValueError):
                    es.parse(arguments)


class MainTest(unittest.TestCase):
    def run_main(self, *arguments: str) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = es.main(list(arguments))
        return code, out.getvalue(), err.getvalue()

    def test_prints_who_pays_whom(self) -> None:
        code, out, _ = self.run_main("Asha:1200.50", "Ravi:300", "Mira:0")
        self.assertEqual(code, 0)
        # 1500.50 split 3 ways is 500.16 with 2 extra cents, carried by Asha and Mira.
        self.assertEqual(out.splitlines(), ["Mira pays Asha 500.17", "Ravi pays Asha 200.16"])

    def test_even_group(self) -> None:
        self.assertEqual(self.run_main("A:5", "B:5")[1].strip(), "Everyone is already even.")

    def test_bad_input_exits_2(self) -> None:
        code, out, err = self.run_main("Asha:x")
        self.assertEqual((code, out), (2, ""))
        self.assertIn("is not an amount", err)

    def test_limit_applies_to_each_amount(self) -> None:
        code, out, err = self.run_main("Asha:1000000000000", "Ravi:999999999999.98")
        self.assertEqual((code, out, err), (0, "Ravi pays Asha 0.01\n", ""))

    def test_amount_above_limit_exits_2(self) -> None:
        for amount in ("1000000000000.01", "999999999999999999999999999.99", "1e5000", "1e999999"):
            with self.subTest(amount=amount):
                code, out, err = self.run_main(f"Asha:{amount}", "Ravi:1")
                self.assertEqual((code, out), (2, ""))
                self.assertEqual(err, f"error: {amount!r} exceeds the limit of 1000000000000\n")

    def test_non_finite_amount_exits_2(self) -> None:
        for amount in ("sNaN", "NaN", "Infinity"):
            with self.subTest(amount=amount):
                code, out, err = self.run_main(f"Asha:{amount}", "Ravi:1")
                self.assertEqual((code, out), (2, ""))
                self.assertEqual(err, f"error: {amount!r} must be finite\n")

    def test_summary_prints_aligned_shares_and_total_for_uneven_split(self) -> None:
        code, out, _ = self.run_main("--summary", "Asha:1200.50", "Ravi:300", "Mira:0")
        self.assertEqual(code, 0)
        self.assertEqual(
            out.splitlines(),
            [
                "Asha  paid 1200.50  share 500.17",
                "Mira  paid    0.00  share 500.17",
                "Ravi  paid  300.00  share 500.16",
                "Total      1500.50",
                "Mira pays Asha 500.17",
                "Ravi pays Asha 200.16",
            ],
        )

    def test_name_containing_summary_is_treated_as_a_name(self) -> None:
        code, out, _ = self.run_main("--summary:10", "Asha:0")
        self.assertEqual(code, 0)
        self.assertEqual(out.splitlines(), ["Asha pays --summary 5.00"])

        code2, out2, _ = self.run_main("--summary", "--summary:10", "Asha:0")
        self.assertEqual(code2, 0)
        self.assertEqual(
            out2.splitlines(),
            [
                "--summary  paid 10.00  share 5.00",
                "Asha       paid  0.00  share 5.00",
                "Total           10.00",
                "Asha pays --summary 5.00",
            ],
        )


if __name__ == "__main__":
    unittest.main()
