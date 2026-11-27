# Step-by-step linear system solver

Solves a square linear system with Gaussian elimination written from scratch and prints every row operation, so the work can be checked by hand.

## Example

```
 2x +  y −  z =   8
−3x −  y + 2z = −11
−2x +  y + 2z =  −3
```

`python gauss_solver.py` prints the augmented matrix after each step. The first step and the result:

```
1. R2 ← R2 − (−3/2)·R1
[  2    1   −1 |  8 ]
[  0  1/2  1/2 |  1 ]
[ −2    1    2 | −3 ]

...

Status: unik
x = 2.00
y = 3.00
z = -1.00
```

## Use

Python 3.10 or newer. The solver needs only the standard library.

```python
from gauss_solver import solve, format_log, format_solusi

result = solve([[2, 1, -1], [-3, -1, 2], [-2, 1, 2]], [8, -11, -3])
print(result.status)                 # "unik"
print(format_log(result.log))        # every step with its matrix
print(format_solusi(result.solusi))  # only when the status is "unik"
```

Identifiers and log text are in Indonesian:

| Status | Meaning | Example |
|---|---|---|
| `unik` | exactly one solution | the system above |
| `tak_ada_solusi` | no solution: a row reads `0 = c` with c ≠ 0 | x + y = 1 and x + y = 2 |
| `tak_hingga` | infinitely many solutions | x + y = 1 and 2x + 2y = 2 |

`solusi` is a list of `Fraction`, or `None` unless the status is `unik`. A non-square A, a B of the wrong length or an empty matrix raises `ValueError`.

## Design decisions

- **Exact arithmetic.** Everything uses `fractions.Fraction`, so the log shows `1/2` instead of `0.5` and a zero pivot is a plain `== 0` check with no float tolerance.
- **Swap only when forced.** Rows are exchanged only when the pivot is zero, so the log reads like working by hand.

## Limitations

For `tak_hingga` the solver reports the status only, with no parametric solution.

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

The tests cover unique, unsolvable and underdetermined systems, a zero pivot in the first row, 30 random systems checked against NumPy, and malformed dimensions.

## License

[MIT](LICENSE)
