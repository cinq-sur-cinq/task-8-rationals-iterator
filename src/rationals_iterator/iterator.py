from fractions import Fraction
from math import gcd


class RationalsIterator:
    def __init__(self) -> None:
        self._diagonal = 2
        self._numerator = 1
        self._pending: Fraction | None = Fraction(0)

    def __iter__(self) -> "RationalsIterator":
        return self

    def __next__(self) -> Fraction:
        if self._pending is not None:
            value = self._pending
            self._pending = None
            return value

        while True:
            # same sum: 1/3, 2/2, 3/1. then move to the next sum
            numerator = self._numerator
            denominator = self._diagonal - numerator
            self._numerator += 1
            if self._numerator == self._diagonal:
                self._diagonal += 1
                self._numerator = 1

            # 2/2 already showed up as 1/1
            if gcd(numerator, denominator) == 1:
                value = Fraction(numerator, denominator)
                self._pending = -value
                return value
