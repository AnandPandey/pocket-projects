import contextlib
import io
import unittest

import unit_converter as uc


class ConvertUnitTest(unittest.TestCase):
    def test_required_conversion_values(self) -> None:
        cases = [
            (100, "c", "f", 212.0, "F"),
            (0, "c", "k", 273.15, "K"),
            (1, "mi", "m", 1609.344, "m"),
            (1, "in", "cm", 2.54, "cm"),
            (1, "lb", "g", 453.59237, "g"),
        ]
        for value, src, dst, expected, label in cases:
            with self.subTest(value=value, src=src, dst=dst):
                result, out_label = uc.convert_unit(value, src, dst)
                self.assertAlmostEqual(result, expected, places=9)
                self.assertEqual(out_label, label)

    def test_case_insensitive_units(self) -> None:
        result, label = uc.convert_unit(2, "KM", "M")
        self.assertEqual(result, 2000.0)
        self.assertEqual(label, "m")

    def test_round_trip_conversions(self) -> None:
        mid, _ = uc.convert_unit(2.5, "kg", "lb")
        back, _ = uc.convert_unit(mid, "lb", "kg")
        self.assertAlmostEqual(back, 2.5, places=9)

        f_val, _ = uc.convert_unit(-40, "c", "f")
        self.assertAlmostEqual(f_val, -40.0, places=9)
        c_val, _ = uc.convert_unit(f_val, "f", "c")
        self.assertAlmostEqual(c_val, -40.0, places=9)

    def test_negative_temperature_valid(self) -> None:
        result, label = uc.convert_unit(-10, "c", "f")
        self.assertAlmostEqual(result, 14.0, places=9)
        self.assertEqual(label, "F")

    def test_below_absolute_zero_raises(self) -> None:
        for value, unit in ((-300, "c"), (-500, "f"), (-1, "k")):
            with self.subTest(value=value, unit=unit):
                with self.assertRaises(ValueError):
                    uc.convert_temperature(value, unit, "k")

    def test_mixed_kinds_raise(self) -> None:
        with self.assertRaises(ValueError):
            uc.convert_unit(1, "kg", "m")

    def test_unknown_unit_raises(self) -> None:
        with self.assertRaises(ValueError):
            uc.convert_unit(1, "stone", "kg")
        with self.assertRaises(ValueError):
            uc.convert_unit(1, "m", "furlong")


class FormatAndCliTest(unittest.TestCase):
    def run_cli(self, *args: str) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = uc.main(list(args))
        return code, out.getvalue(), err.getvalue()

    def test_format_value_trims_trailing_zeros(self) -> None:
        self.assertEqual(uc.format_value(212.0), "212")
        self.assertEqual(uc.format_value(273.1500), "273.15")
        self.assertEqual(uc.format_value(-0.0), "0")
        self.assertEqual(uc.format_value(5.51155655), "5.511557")

    def test_cli_outputs(self) -> None:
        expected = [
            (["100", "c", "f"], "212 F\n"),
            (["0", "c", "k"], "273.15 K\n"),
            (["1", "mi", "m"], "1609.344 m\n"),
            (["1", "in", "cm"], "2.54 cm\n"),
            (["1", "lb", "g"], "453.59237 g\n"),
        ]
        for args, stdout_expected in expected:
            with self.subTest(args=args):
                code, out, err = self.run_cli(*args)
                self.assertEqual(code, 0)
                self.assertEqual(out, stdout_expected)
                self.assertEqual(err, "")

    def test_cli_error_cases_exit_2(self) -> None:
        bad_cases = [
            ["100", "c"],
            ["abc", "m", "cm"],
            ["nan", "m", "cm"],
            ["1", "kg", "m"],
            ["1", "xyz", "m"],
            ["-300", "c", "k"],
        ]
        for args in bad_cases:
            with self.subTest(args=args):
                code, out, err = self.run_cli(*args)
                self.assertEqual(code, 2)
                self.assertEqual(out, "")
                self.assertTrue(err.startswith("error: "))


if __name__ == "__main__":
    unittest.main()
