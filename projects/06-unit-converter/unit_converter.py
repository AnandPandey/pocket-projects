"""Convert a numeric value between length, mass, and temperature units.

    python unit_converter.py 100 c f
    python unit_converter.py 1 mi m
    python unit_converter.py 2.5 kg lb

Uses standard library only. Prints results rounded to at most 6 decimals.
"""

from __future__ import annotations

import math
import sys

# Base units: meter ('m') for length, gram ('g') for mass.
LENGTH_FACTORS = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "km": 1000.0,
    "in": 0.0254,
    "ft": 0.3048,
    "yd": 0.9144,
    "mi": 1609.344,
}

MASS_FACTORS = {
    "g": 1.0,
    "kg": 1000.0,
    "oz": 28.349523125,
    "lb": 453.59237,
}

TEMP_UNITS = {"c": "C", "f": "F", "k": "K"}


def unit_kind(unit: str) -> str:
    """Return the category name ('length', 'mass', or 'temperature') for a unit."""
    key = unit.lower()
    if key in LENGTH_FACTORS:
        return "length"
    if key in MASS_FACTORS:
        return "mass"
    if key in TEMP_UNITS:
        return "temperature"
    raise ValueError(f"unknown unit {unit!r}")


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Convert temperature between c, f, and k, rejecting values below absolute zero."""
    src, dst = from_unit.lower(), to_unit.lower()
    if src not in TEMP_UNITS or dst not in TEMP_UNITS:
        bad = from_unit if src not in TEMP_UNITS else to_unit
        raise ValueError(f"unknown unit {bad!r}")

    if src == "c":
        kelvin = value + 273.15
    elif src == "f":
        kelvin = (value - 32.0) * 5.0 / 9.0 + 273.15
    else:
        kelvin = value
    if kelvin < 0.0:
        raise ValueError(f"{value} {TEMP_UNITS[src]} is below absolute zero")
    if dst == "c":
        return kelvin - 273.15
    if dst == "f":
        return (kelvin - 273.15) * 9.0 / 5.0 + 32.0
    return kelvin


def convert_unit(value: float, from_unit: str, to_unit: str) -> tuple[float, str]:
    """Convert value from from_unit to to_unit and return (result, display_unit)."""
    if not math.isfinite(value):
        raise ValueError("value must be a finite number")

    src, dst = from_unit.lower(), to_unit.lower()
    src_kind, dst_kind = unit_kind(src), unit_kind(dst)
    if src_kind != dst_kind:
        raise ValueError(f"cannot convert {src_kind} ({from_unit}) to {dst_kind} ({to_unit})")
    if src_kind == "temperature":
        return convert_temperature(value, src, dst), TEMP_UNITS[dst]
    factors = LENGTH_FACTORS if src_kind == "length" else MASS_FACTORS
    return value * factors[src] / factors[dst], dst


def format_value(num: float) -> str:
    """Format num rounded to at most 6 decimal places without trailing zeros."""
    rounded = round(num, 6)
    return "0" if rounded == 0 else f"{rounded:.6f}".rstrip("0").rstrip(".")


def main(argv: list[str] | None = None) -> int:
    arguments = sys.argv[1:] if argv is None else argv
    if arguments in (["-h"], ["--help"]):
        print("usage: unit_converter.py VALUE FROM_UNIT TO_UNIT")
        return 0
    if len(arguments) != 3:
        print("error: usage: unit_converter.py VALUE FROM_UNIT TO_UNIT", file=sys.stderr)
        return 2

    raw_value, from_unit, to_unit = arguments
    try:
        value = float(raw_value)
        result, label = convert_unit(value, from_unit, to_unit)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    print(f"{format_value(result)} {label}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
