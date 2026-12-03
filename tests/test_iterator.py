from fractions import Fraction
from itertools import islice

import pytest

from rationals_iterator import RationalsIterator


def test_first_fractions():
    values = list(islice(RationalsIterator(), 15))

    assert values == [
        Fraction(0),
        Fraction(1), Fraction(-1),
        Fraction(1, 2), Fraction(-1, 2),
        Fraction(2), Fraction(-2),
        Fraction(1, 3), Fraction(-1, 3),
        Fraction(3), Fraction(-3),
        Fraction(1, 4), Fraction(-1, 4),
        Fraction(2, 3), Fraction(-2, 3),
    ]
    assert all(isinstance(value, Fraction) for value in values)


def test_iter_keeps_the_current_position():
    rationals = RationalsIterator()
    assert next(rationals) == 0
    assert iter(rationals) is rationals
    assert next(iter(rationals)) == 1


def test_iterators_have_their_own_position():
    first = RationalsIterator()
    second = RationalsIterator()

    assert next(first) == 0
    assert next(first) == 1
    assert next(second) == 0
    assert next(first) == -1
    assert next(second) == 1


def test_slicing_keeps_the_pending_negative():
    rationals = RationalsIterator()

    assert list(islice(rationals, 4))[-1] == Fraction(1, 2)
    assert list(islice(rationals, 3)) == [Fraction(-1, 2), Fraction(2), Fraction(-2)]


@pytest.mark.parametrize("limit", [1, 2, 3, 4, 5, 24, 128])
def test_complete_diagonals(limit):
    # Fraction does the reducing here, so the set drops things like 2/4.
    expected = {
        Fraction(numerator, denominator)
        for denominator in range(1, limit + 1)
        for numerator in range(-limit, limit + 1)
        if abs(numerator) + denominator <= limit
    }
    ordered = sorted(
        expected,
        key=lambda value: (
            abs(value.numerator) + value.denominator,
            abs(value.numerator),
            value < 0,
        ),
    )
    rationals = RationalsIterator()

    assert list(islice(rationals, len(ordered))) == ordered
    assert next(rationals) == Fraction(1, limit)
