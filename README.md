# lumens

Clock page CLK2612251800A, published 2026-12-25 18:00 UTC.

lumens is one small Python file that works out the total lumens for lighting a room. It needs Python 3 and nothing else.

## Worked values

Every row below was printed by the script itself.

| area_m2 | lux | result |
|---|---|---|
| 6 | 100 | 750 lumens |
| 6 | 150 | 1125 lumens |
| 6 | 300 | 2250 lumens |
| 6 | 500 | 3750 lumens |
| 6 | 750 | 5625 lumens |
| 9 | 100 | 1125 lumens |
| 9 | 150 | 1688 lumens |
| 9 | 300 | 3375 lumens |
| 9 | 500 | 5625 lumens |
| 9 | 750 | 8438 lumens |
| 12 | 100 | 1500 lumens |
| 12 | 150 | 2250 lumens |
| 12 | 300 | 4500 lumens |
| 12 | 500 | 7500 lumens |
| 12 | 750 | 11250 lumens |
| 18 | 100 | 2250 lumens |
| 18 | 150 | 3375 lumens |
| 18 | 300 | 6750 lumens |
| 18 | 500 | 11250 lumens |
| 18 | 750 | 16875 lumens |
| 25 | 100 | 3125 lumens |
| 25 | 150 | 4688 lumens |
| 25 | 300 | 9375 lumens |
| 25 | 500 | 15625 lumens |
| 25 | 750 | 23438 lumens |
| 40 | 100 | 5000 lumens |
| 40 | 150 | 7500 lumens |
| 40 | 300 | 15000 lumens |
| 40 | 500 | 25000 lumens |
| 40 | 750 | 37500 lumens |

## Run it

```sh
python3 lumens.py 12 300
```

Output:

```
4500 lumens
```

The arguments, in order, are area_m2, lux. All of them are plain numbers.

## Sample calls

The same calls as typed in a terminal:

```console
$ python3 lumens.py 6 100
750 lumens
$ python3 lumens.py 6 150
1125 lumens
$ python3 lumens.py 6 300
2250 lumens
$ python3 lumens.py 6 500
3750 lumens
$ python3 lumens.py 6 750
5625 lumens
$ python3 lumens.py 9 100
1125 lumens
$ python3 lumens.py 9 150
1688 lumens
$ python3 lumens.py 9 300
3375 lumens
$ python3 lumens.py 9 500
5625 lumens
$ python3 lumens.py 9 750
8438 lumens
$ python3 lumens.py 12 100
1500 lumens
$ python3 lumens.py 12 150
2250 lumens
$ python3 lumens.py 12 300
4500 lumens
$ python3 lumens.py 12 500
7500 lumens
$ python3 lumens.py 12 750
11250 lumens
$ python3 lumens.py 18 100
2250 lumens
$ python3 lumens.py 18 150
3375 lumens
$ python3 lumens.py 18 300
6750 lumens
$ python3 lumens.py 18 500
11250 lumens
$ python3 lumens.py 18 750
16875 lumens
$ python3 lumens.py 25 100
3125 lumens
$ python3 lumens.py 25 150
4688 lumens
$ python3 lumens.py 25 300
9375 lumens
$ python3 lumens.py 25 500
15625 lumens
$ python3 lumens.py 25 750
23438 lumens
$ python3 lumens.py 40 100
5000 lumens
$ python3 lumens.py 40 150
7500 lumens
$ python3 lumens.py 40 300
15000 lumens
$ python3 lumens.py 40 500
25000 lumens
$ python3 lumens.py 40 750
37500 lumens
```

## Notes

A maintenance factor of 0.8 covers dust and ageing. Dark walls absorb light and call for more.

## The whole file

```python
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
```
## Behaviour

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## From Python

```python
>>> from lumens import calc
>>> calc(12, 300)
'4500'
```

