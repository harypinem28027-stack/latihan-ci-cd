import pytest

from main import bagi, kali, kurang, tambah


def test_tambah() -> None:
    assert tambah(2, 3) == 5


def test_kurang() -> None:
    assert kurang(5, 3) == 2


def test_kali() -> None:
    assert kali(4, 3) == 12


def test_bagi() -> None:
    assert bagi(10, 4) == 2.5


def test_bagi_dengan_nol() -> None:
    with pytest.raises(ValueError):
        bagi(1, 0)
