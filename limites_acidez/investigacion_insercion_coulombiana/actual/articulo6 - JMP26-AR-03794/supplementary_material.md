# Supplementary Material: Spin-resolved nuclear deletion and insertion in mobile Coulomb systems

**Alfonso Villar García**

This supplement accompanies the manuscript. It provides the exact-arithmetic checks for the Young-branching weights, spin-one examples, and block-deletion probabilities reported in the main text. The complete script uses only the Python standard library and requires no external data, packages, or network access.

## S.1 Reproduction instructions

Use Python 3.8 or later. Save the complete source listing in Sec. S.3 as `reproduce.py`, then run:

```text
python reproduce.py
```

The script prints the results shown in Sec. S.2 and verifies them with assertions. Do not use Python's `-O` option, which disables these checks.

## S.2 Reference output

The output below is the complete standard output of the script.

```text
Young dimension ratios agree with the Casimir weights for all sectors with 1 <= n <= 40.
| n | S | w_- | w_+ |
| ---: | ---: | ---: | ---: |
| 4 | 0 | 0 | 1 |
| 5 | 1/2 | 2/5 | 3/5 |
| 8 | 3 | 6/7 | 1/7 |
| 20 | 9 | 18/19 | 1/19 |
| 20 | 10 | 1 | 0 |
(3,1): w(J=0,1,2) = 0, 3/4, 1/4.
(2,1,1): w(J=0,1,2) = 1/3, 1/4, 5/12.
Block weights agree with the reflected path count in all sectors through n=12.
Six particles, S=2: tr(Pi B^k), k=0..4 = 40, 1140, 34920, 1129680, 38044080
Six particles, S=2: chi_B(t) = (t-42)(t-36)^5(t-27)^16(t^2-54t+624)^9
lambda=(10, 1, 1): chi_B coefficients (1, -144)
lambda=(11, 1, 0): chi_B coefficients (1, -132)
lambda=(9, 2, 1): chi_B coefficients (1, -135)
lambda=(10, 2, 0): chi_B coefficients (1, -102)
lambda=(6, 3, 3): chi_B coefficients (1, -120)
lambda=(7, 3, 2): chi_B coefficients (1, -114)
lambda=(8, 3, 1): chi_B coefficients (1, -234, 13344)
lambda=(9, 3, 0): chi_B coefficients (1, -174, 6624)
lambda=(6, 4, 2): chi_B coefficients (1, -102)
lambda=(7, 4, 1): chi_B coefficients (1, -204, 9459)
lambda=(8, 4, 0): chi_B coefficients (1, -102)
lambda=(5, 5, 2): chi_B coefficients (1, -84)
lambda=(6, 5, 1): chi_B coefficients (1, -90)
lambda=(7, 5, 0): chi_B coefficients (1, -174, 7224)
Weighted spin-three multiplicities: [0, 66, 374, 5665, 5764, 3069, 0]; total 14938
Spin-one characteristic polynomials verified for (n,S)=(6,2) and (12,3).
```

## S.3 Complete Python source

Save this listing as `reproduce.py`.

```python
"""Check the spin-branch examples and block probability in exact arithmetic."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial


def weights(n, s):
    mean = s * (s + 1) * (1 - F(2, n)) + F(3, 4)
    low, high = (s - F(1, 2)) * (s + F(1, 2)), (s + F(1, 2)) * (s + F(3, 2))
    upper = (mean - low) / (high - low)
    return 1 - upper, upper


def two_row_dimension(a, b):
    if a < b or b < 0:
        return 0
    return comb(a + b, b) - (comb(a + b, b - 1) if b else 0)


def spin_character(cycles, spin):
    counts = Counter(sum(k * m for k, m in zip(cycles, labels))
                     for labels in product((-1, 0, 1), repeat=len(cycles)))
    return counts[spin] - counts[spin + 1]


def block_weights(n, s, k):
    distribution = {F(s): F(1)}
    for count in range(n, n - k, -1):
        next_distribution = Counter()
        for spin, probability in distribution.items():
            for shift, weight in zip((-F(1, 2), F(1, 2)), weights(count, spin)):
                if weight:
                    next_distribution[spin + shift] += probability * weight
        assert sum(next_distribution.values()) == 1
        distribution = next_distribution
    return distribution


def two_row_paths(k, b, c, d):
    return sum(sign * comb(k, j) for sign, j in ((1, b - d), (-1, b - c - 1))
               if 0 <= j <= k)


def multiply(left, right):
    out = [[0] * len(right[0]) for _ in left]
    for row, target in zip(left, out):
        for value, source in zip(row, right):
            if value:
                for col, entry in enumerate(source):
                    target[col] += value * entry
    return out


def trace(matrix):
    return sum(row[i] for i, row in enumerate(matrix))


def charpoly_from_traces(traces):
    coefficients = [1]
    for k in range(1, len(traces) + 1):
        coefficient, remainder = divmod(
            -sum(coefficients[k - j] * traces[j - 1] for j in range(1, k + 1)), k
        )
        assert remainder == 0
        coefficients.append(coefficient)
    return tuple(coefficients)


def check_six_spin_certificate():
    basis = [m for m in product((-1, 0, 1), repeat=6) if sum(m) == 2]
    index = {m: i for i, m in enumerate(basis)}
    size = len(basis)

    def add(left, right):
        return [[a + b for a, b in zip(u, v)] for u, v in zip(left, right)]

    def shifted(matrix, scalar):
        return [[v - scalar * (i == j) for j, v in enumerate(row)]
                for i, row in enumerate(matrix)]

    d = [[0] * size for _ in basis]
    b = [[0] * size for _ in basis]
    for i in range(6):
        x = [[0] * size for _ in basis]
        for u, m in enumerate(basis):
            x[u][u] = 2 + m[i] * (2 - m[i])
            for j in range(6):
                if j == i:
                    continue
                for step in (-1, 1):
                    dest = list(m)
                    dest[i] += step
                    dest[j] -= step
                    if tuple(dest) in index:
                        x[index[tuple(dest)]][u] += 1
        d = add(d, x)
        b = add(b, multiply(x, x))
    restricted = shifted(d, 12)
    for root in (20, 30, 42):
        restricted = multiply(shifted(d, root), restricted)
    scale = 72576
    assert trace(restricted) == 40 * scale
    # The annihilator gives five possible roots; four traces and the dimension
    # determine their multiplicities by an invertible Vandermonde system.
    power = restricted
    low, high = 2, 54
    for k, reported in enumerate((1140, 34920, 1129680, 38044080), 1):
        power = multiply(b, power)
        assert trace(power) == scale * reported
        assert reported == 42**k + 5 * 36**k + 16 * 27**k + 9 * high
        low, high = high, 54 * high - 624 * low
    for root in (27, 36, 42):
        restricted = multiply(shifted(b, root), restricted)
    quadratic = shifted(multiply(b, shifted(b, 54)), -624)
    assert not any(map(any, multiply(quadratic, restricted)))
    print("Six particles, S=2: tr(Pi B^k), k=0..4 = 40, 1140, 34920, 1129680, 38044080")
    print("Six particles, S=2: chi_B(t) = (t-42)(t-36)^5(t-27)^16(t^2-54t+624)^9")


def spin_one_action(m, steps):
    coefficient = 1
    for step in steps:
        coefficient *= 1 - step * m if step else m
        m += step
        if not coefficient:
            break
    return m, coefficient


def reduced_moment_matrix(p, q, magnetic, n):
    """Matrix of 8*n*A on magnetic weight M of Sym^p(V) x Sym^q(V*)."""
    def occupations(n):
        return [(a, n - a - c, c) for a in range(n + 1) for c in range(n - a + 1)]

    def act(vector, steps, dual_sign=1):
        result = Counter()
        for state, coefficient in vector.items():
            for i, count in enumerate(state):
                if not count:
                    continue
                target, factor = spin_one_action(i % 3 - 1, steps)
                if factor:
                    dest = list(state)
                    dest[i] -= 1
                    dest[i - i % 3 + target + 1] += 1
                    result[tuple(dest)] += coefficient * count * factor * (dual_sign if i >= 3 else 1)
        return result

    basis = [u + v for u, v in product(occupations(p), occupations(q))
             if u[2] + v[2] - u[0] - v[0] == magnetic]
    index = {state: i for i, state in enumerate(basis)}
    matrix = [[0] * len(basis) for _ in basis]
    scalar = F(16 * (n - p + q), 3) + 4
    assert scalar.denominator == 1
    scalar = int(scalar)
    for col, state in enumerate(basis):
        vector = {state: 1}
        output = Counter({state: scalar * magnetic * (magnetic + 1)})
        for dest, value in act(act(vector, (1,)), (-1,)).items():
            output[dest] += scalar * value
        for a, b in product((-1, 0, 1), repeat=2):
            scale = (1 if a else 2) * (1 if b else 2)
            local = act(vector, (-a, -b), -1)
            for dest, value in act(vector, (-b, -a), -1).items():
                local[dest] += value
            for dest, value in act(act(local, (b,)), (a,)).items():
                output[dest] += scale * value
        for dest, value in output.items():
            matrix[index[dest]][col] = value
    return matrix


def reduced_spin_polynomial(p, q, spin, n):
    weight = reduced_moment_matrix(p, q, spin, n)
    higher_weight = reduced_moment_matrix(p, q, spin + 1, n)
    dimension = len(weight) - len(higher_weight)
    traces = []
    w_power, h_power = weight, higher_weight
    for k in range(dimension):
        traces.append(trace(w_power) - trace(h_power))
        if k + 1 < dimension:
            w_power, h_power = multiply(weight, w_power), multiply(higher_weight, h_power)
    return charpoly_from_traces(traces)


def check_twelve_spin_polynomials():
    # Entries follow increasing third-row length; (1,) denotes no spin three.
    factors = (
        ((1,),),
        ((1, -132), (1, -144)),
        ((1, -102), (1, -135), (1,)),
        ((1, -174, 6624), (1, -234, 13344), (1, -114), (1, -120)),
        ((1, -102), (1, -204, 9459), (1, -102), (1,), (1,)),
        ((1, -174, 7224), (1, -90), (1, -84)),
        ((1,),),
    )
    shapes = set()
    contributions = []
    for q, (row, total) in enumerate(zip(factors, (0, 66, 374, 5665, 5764, 3069, 0))):
        p = 12 - 2 * q
        assert len(row) == min(p, q) + 1
        contribution = 0
        expected = [1]
        for j in reversed(range(len(row))):
            factor = row[j]
            a, b, c = p + q - j, q, j
            shapes.add((a, b, c))
            dimension = F(factorial(12) * (a-b+1) * (a-c+2) * (b-c+1),
                          factorial(a+2) * factorial(b+1) * factorial(c))
            assert dimension.denominator == 1
            contribution += int(dimension) * (len(factor) - 1)
            polynomial = [0] * (len(expected) + len(factor) - 1)
            for i, left in enumerate(expected):
                for k, right in enumerate(factor):
                    polynomial[i + k] += left * right
            expected = polynomial
            assert reduced_spin_polynomial(p-j, q-j, 3, 12) == tuple(
                coefficient * 8**k for k, coefficient in enumerate(expected)
            )
            if len(factor) > 1:
                print(f"lambda={(a, b, c)}: chi_B coefficients {factor}")
        assert contribution == total
        contributions.append(contribution)
    assert shapes == {(a, b, 12-a-b) for a in range(13) for b in range(a+1)
                      if 0 <= 12-a-b <= b}
    weights = Counter({0: 1})
    for _ in range(12):
        weights = Counter({m: sum(weights[m-step] for step in (-1, 0, 1))
                           for m in range(-12, 13)})
    assert (weights[3], weights[4]) == (43252, 28314)
    assert sum(contributions) == weights[3] - weights[4] == 14938
    print(f"Weighted spin-three multiplicities: {contributions}; total {sum(contributions)}")


if __name__ == "__main__":
    for n in range(1, 41):
        for b in range(n // 2 + 1):
            a = n - b
            s = F(a - b, 2)
            d = two_row_dimension(a, b)
            lower, upper = weights(n, s)
            assert lower == F(two_row_dimension(a - 1, b), d)
            assert upper == F(two_row_dimension(a, b - 1), d)
    print("Young dimension ratios agree with the Casimir weights for all sectors with 1 <= n <= 40.")
    print("| n | S | w_- | w_+ |\n| ---: | ---: | ---: | ---: |")
    for n, s in ((4, 0), (5, F(1, 2)), (8, 3), (20, 9), (20, 10)):
        lower, upper = weights(n, s)
        assert upper == (s + 1) * (1 - 2 * F(s) / n) / (2 * s + 1)
        print(f"| {n} | {s} | {lower} | {upper} |")
    assert tuple(spin_character(c, 1) for c in ((1, 1, 1, 1), (2, 1, 1), (2, 2), (3, 1), (4,))) == (6, 0, -2, 0, 0)
    assert tuple(spin_character(c, 0) for c in ((1, 1, 1), (2, 1), (3,))) == (1, -1, 1)
    for shape, singlet_weight in (("(3,1)", F(0)), ("(2,1,1)", F(1, 3))):
        upper = (1 + 2 * singlet_weight) / 4
        middle = 1 - singlet_weight - upper
        assert 2 * middle + 6 * upper == 3
        print(f"{shape}: w(J=0,1,2) = {singlet_weight}, {middle}, {upper}.")
    for n in range(3, 25):
        for k in range(1, n):
            assert block_weights(n, F(n, 2) - 1, k)[F(n - k, 2)] == F(k, n - 1)
    assert block_weights(6, 0, 3) == {F(1, 2): F(4, 5), F(3, 2): F(1, 5)}
    for n in range(2, 13):
        for b in range(n // 2 + 1):
            a = n - b
            for k in range(1, n):
                actual = block_weights(n, F(a - b, 2), k)
                for d in range((n - k) // 2 + 1):
                    c = n - k - d
                    paths = two_row_paths(k, b, c, d) if c <= a and d <= b else 0
                    assert actual.get(F(c - d, 2), 0) == F(
                        paths * two_row_dimension(c, d), two_row_dimension(a, b)
                    )
    print("Block weights agree with the reflected path count in all sectors through n=12.")
    check_six_spin_certificate()
    check_twelve_spin_polynomials()
    print("Spin-one characteristic polynomials verified for (n,S)=(6,2) and (12,3).")
```
