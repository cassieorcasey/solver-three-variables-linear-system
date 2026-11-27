"""Test gauss_solver.py. numpy hanya dipakai di sini, sebagai pembanding."""

import random
from fractions import Fraction

import numpy as np
import pytest

from gauss_solver import TAK_ADA, TAK_HINGGA, UNIK, format_log, format_solusi, solve

CONTOH_A = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
CONTOH_B = [8, -11, -3]


def test_unik():
    hasil = solve(CONTOH_A, CONTOH_B)
    assert hasil.status == UNIK
    assert hasil.solusi == [2, 3, -1]


def test_tak_ada_solusi():
    hasil = solve([[1, 1], [1, 1]], [1, 2])
    assert hasil.status == TAK_ADA
    assert hasil.solusi is None


def test_tak_hingga():
    hasil = solve([[1, 1], [2, 2]], [1, 2])
    assert hasil.status == TAK_HINGGA
    assert hasil.solusi is None


def test_pivot_nol_di_baris_pertama():
    hasil = solve([[0, 1], [1, 0]], [2, 3])
    assert hasil.status == UNIK
    assert hasil.solusi == [3, 2]
    assert any("↔" in langkah.deskripsi for langkah in hasil.log)


def test_acak_cocok_dengan_numpy():
    rng = random.Random(2026)
    diuji = 0
    while diuji < 30:
        n = rng.randint(2, 5)
        A = [[rng.randint(-9, 9) for _ in range(n)] for _ in range(n)]
        B = [rng.randint(-50, 50) for _ in range(n)]
        # Determinan matriks bulat adalah bilangan bulat: |det| < 0,5 berarti singular.
        if abs(np.linalg.det(A)) < 0.5:
            continue
        hasil = solve(A, B)
        assert hasil.status == UNIK
        assert [float(v) for v in hasil.solusi] == pytest.approx(
            np.linalg.solve(A, B).tolist(), rel=1e-8, abs=1e-8
        )
        diuji += 1


def test_desimal_dihitung_eksak():
    hasil = solve([[0.1]], [0.3])
    assert hasil.solusi == [Fraction(3)]


def test_input_tidak_diubah():
    A, B = [[0, 1], [1, 1]], [2, 3]
    solve(A, B)
    assert A == [[0, 1], [1, 1]]
    assert B == [2, 3]


@pytest.mark.parametrize(
    "A, B",
    [
        ([], []),
        ([[1, 2]], [1]),
        ([[1, 0], [0, 1]], [1]),
        ([[1, 0], [0]], [1, 1]),
    ],
)
def test_dimensi_salah(A, B):
    with pytest.raises(ValueError):
        solve(A, B)


def test_format_keluaran():
    hasil = solve(CONTOH_A, CONTOH_B)
    assert format_log(hasil.log).startswith("0. Matriks augmented [A | B]")
    assert format_solusi(hasil.solusi) == "x = 2.00\ny = 3.00\nz = -1.00"
