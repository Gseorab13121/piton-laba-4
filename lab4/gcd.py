"""НОД двух целых чисел по алгоритму Евклида."""


def _check(a, b):
    if type(a) is not int or type(b) is not int:
        raise TypeError("Оба числа должны быть целыми")


def gcd_iterative(a, b):
    _check(a, b)
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def gcd_recursive(a, b):
    _check(a, b)
    if b == 0:
        return abs(a)
    return gcd_recursive(b, a % b)
