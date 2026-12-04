def _normalize(a: int, b: int) -> tuple[int, int]:
    if type(a) is not int or type(b) is not int:
        raise TypeError("Оба аргумента должны быть целыми числами")
    return abs(a), abs(b)


def gcd_iterative(a: int, b: int) -> int:
    a, b = _normalize(a, b)
    while b != 0:
        a, b = b, a % b
    return a


def gcd_recursive(a: int, b: int) -> int:
    a, b = _normalize(a, b)
    return _gcd_recursive(a, b)


def _gcd_recursive(a: int, b: int) -> int:
    if b == 0:
        return a
    return _gcd_recursive(b, a % b)
