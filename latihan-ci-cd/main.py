def tambah(a: int, b: int) -> int:
    return a + b


def kurang(a: int, b: int) -> int:
    return a - b


def kali(a: int, b: int) -> int:
    return a * b


def bagi(a: int, b: int) -> float:
    if b == 0:
        raise ValueError("pembagi tidak boleh nol")
    return a / b
