from math import isqrt


def add(a, b):
    return a + b


def divide(a, b):
    return a / b


def is_prime_number(n: int) -> bool:
    if n < 2:
        return False
    return all(n % divisor != 0 for divisor in range(2, isqrt(n) + 1))
