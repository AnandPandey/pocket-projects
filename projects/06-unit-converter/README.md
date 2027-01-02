# 06 · Unit converter

> Convert numbers between length, mass, and temperature units from the terminal.

## What you will learn

- Converting linear units using a base unit (`m` for length, `g` for mass) and a factor table
- Handling affine conversions (temperature offsets in `c`, `f`, and `k`) with physical bounds
- Consistent numeric formatting (rounding to at most 6 decimals with no trailing zeros)

## Run it

```bash
python unit_converter.py 100 c f
python unit_converter.py 1 mi m
python unit_converter.py 2.5 kg lb
```

```text
212 F
1609.344 m
5.511557 lb
```

Supported units (not case sensitive):

- **Length:** `mm`, `cm`, `m`, `km`, `in`, `ft`, `yd`, `mi`
- **Mass:** `g`, `kg`, `oz`, `lb`
- **Temperature:** `c`, `f`, `k`

Converting between different kinds (for example `kg` to `m`) or passing a temperature below
absolute zero prints `error: ...` to stderr and exits with code `2`.

Numbers are rounded to at most 6 decimal places with trailing zeros stripped (`format_value`).

## How it works

1. `convert_unit` looks up the category (`unit_kind`) of both units. If either is unknown
   or the two categories differ, it raises `ValueError`.
2. Length and mass multiply by the source unit's base factor (to meters or grams) and divide
   by the target unit's factor.
3. `convert_temperature` converts the input to Kelvin first, rejects values below `0 K`
   (`-273.15 C` / `-459.67 F`), and converts to the requested scale.
4. `format_value` formats the result to 6 decimal places and trims trailing zeros.

## Test it

```bash
python -m unittest
```

## Exercises

1. Add volume units (`ml`, `l`, `gal`) using liters as the base unit.
2. Accept expressions with no space between number and unit, like `100C` or `2.5kg`.
