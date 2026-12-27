"""Shared validation and exact print unit conversions."""
import argparse
from fractions import Fraction
import json

UNITS_PER_INCH = {"in": Fraction(1), "mm": Fraction("25.4"), "cm": Fraction("2.54")}


def nonnegative(value):
    try:
        n = Fraction(value)
    except (ValueError, ZeroDivisionError):
        raise argparse.ArgumentTypeError("expected a number") from None
    if not 0 <= n <= 1000000:
        raise argparse.ArgumentTypeError("number out of range")
    return n


def positive(value):
    n = nonnegative(value)
    if n == 0:
        raise argparse.ArgumentTypeError("expected a positive number")
    return n


def count(value):
    n = positive(value)
    if n.denominator != 1:
        raise argparse.ArgumentTypeError("expected a whole number")
    return int(n)


def parser(description, screen=False):
    p = argparse.ArgumentParser(description=description)
    p.add_argument("--size", type=positive, nargs=2, required=True, metavar=("WIDTH", "HEIGHT"))
    p.add_argument("--unit", choices=list(UNITS_PER_INCH) + (["px"] if screen else []), required=True)
    p.add_argument("--ppi", type=positive, help="Target for raster placements in print")
    return p


def emit(report):
    print(json.dumps(report, indent=2, allow_nan=False))
    return 1 if report["review"] else 0
