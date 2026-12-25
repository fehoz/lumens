#!/usr/bin/env python3
"""lumens: total lumens for lighting a room."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: area_m2, lux."""
    return round(a*b/0.8)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: lumens.py area_m2 lux")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "lumens")
