import pytest

from calculator import add, divide, is_prime_number


@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 5), (-5, 2, -3), (0, 0, 0), (0.1, 0.2, 0.3),
])
def test_add(a, b, expected):
    assert add(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a,b,expected", [
    (8, 2, 4), (-7, 2, -3.5), (0, 5, 0), (1, 4, 0.25),
])
def test_divide(a, b, expected):
    assert divide(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("divisor", [0, 0.0, -0.0])
def test_division_by_zero_raises(divisor):
    with pytest.raises(ZeroDivisionError):
        divide(7, divisor)


@pytest.mark.parametrize("n,expected", [
    (-7, False), (0, False), (1, False), (2, True), (3, True),
    (4, False), (49, False), (97, True), (221, False),
])
def test_primality(n, expected):
    assert is_prime_number(n) is expected
