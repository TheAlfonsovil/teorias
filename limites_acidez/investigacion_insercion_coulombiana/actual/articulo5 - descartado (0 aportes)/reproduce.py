"""Check the exact one-dimensional and three-defect examples."""

from fractions import Fraction
from itertools import accumulate


def interaction(f, g, shift):
    if sum(f) or sum(g):
        raise ValueError("Both forces must have zero total force")
    a, b = list(accumulate(f))[:-1], list(accumulate(g))[:-1]
    return sum(value * b[i - shift] for i, value in enumerate(a)
               if 0 <= i - shift < len(b))


if __name__ == "__main__":
    for shift in range(-5, 6):
        assert interaction((1, -1), (1, -2, 1), shift) == {-1: -1, 0: 1}.get(shift, 0)
    derivative = Fraction(3**4 - 3 * 2**4 + 3, 4)
    assert derivative == 9
    print("Section 5: nonzero overlaps only at R=-1 and R=0 (-1 and 1).")
    print(f"Section 6: W'(0) = {derivative}.")
