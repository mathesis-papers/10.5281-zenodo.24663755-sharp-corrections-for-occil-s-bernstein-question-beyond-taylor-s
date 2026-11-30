"""Exact finite checks of the coefficient inequalities and extremizers."""

from fractions import Fraction as Q
from math import comb


def basis(degree, index):
    return [0] * index + [comb(degree, index) * comb(degree - index, shift) * (-1)**shift
                           for shift in range(degree - index + 1)]


def bernstein_samples(function, degree, target):
    coefficients = [Q(0)] * (target + 1)
    for index in range(degree + 1):
        sample = function(Q(index, degree))
        for power, entry in enumerate(basis(degree, index)):
            coefficients[power] += sample * entry
    return coefficients


def recover(monomial):
    residual = list(monomial)
    degree = len(residual) - 1
    result = []
    for index in range(degree + 1):
        vector = basis(degree, index)
        value = residual[index] / vector[index]
        result.append(value)
        residual = [remaining - value * entry for remaining, entry in zip(residual, vector)]
    assert not any(residual)
    return result


def check():
    examples = [
        (lambda x: Q(1, 4) + (x-Q(1, 2))**2, Q(2), True),
        (lambda x: Q(1, 2) + (x-Q(1, 2))**2, Q(2), True),
        (lambda x: Q(1, 4) + x**3 / 3, Q(2), False),
        (lambda x: Q(1, 4) + x**4 / 5 + (1-x)**4 / 10, Q(12, 5), False),
        (lambda x: Q(1, 4) + x / 5, Q(0), True),
    ]
    pairs = 0
    for function, curvature, attains in examples:
        for upper in range(2, 19):
            for lower in range(1, upper):
                low = bernstein_samples(function, lower, upper)
                high = bernstein_samples(function, upper, upper)
                gap = recover([x-y for x, y in zip(low, high)])
                inverse_gap = Q(1, lower) - Q(1, upper)
                bounds = [curvature / 2 * inverse_gap * Q(j*(upper-j), upper*(upper-1))
                          for j in range(upper+1)]
                assert all(0 <= value <= bound for value, bound in zip(gap, bounds))
                threshold = curvature / 2 * Q(upper**2//4, upper*(upper-1))
                assert max(gap) / inverse_gap <= threshold
                if attains:
                    assert gap == bounds and max(gap) / inverse_gap == threshold
                    assert min((threshold-Q(1, 997))*inverse_gap-value for value in gap) < 0
                pairs += 1

    witness = [Q(1, 16), Q(-1, 4), Q(1, 4), Q(0), Q(0)]
    assert recover(witness) == [Q(1, 16), Q(0), Q(-1, 48), Q(0), Q(1, 16)]
    midpoint = [Q(1, 16), Q(-1, 4), Q(1, 4)]
    for degree in range(2, 33):
        assert min(recover(midpoint + [Q(0)]*(degree-2))) < 0
    quartic = lambda x: Q(1, 2) + (x-Q(1, 2))**4
    polynomial = bernstein_samples(quartic, 2, 2)
    midpoint_error, off_center_error = [
        sum(value * point**power for power, value in enumerate(polynomial))-quartic(point)
        for point in (Q(1, 2), Q(1, 4))]
    assert (midpoint_error, off_center_error, off_center_error-midpoint_error) == (Q(1, 32), Q(9, 256), Q(1, 256))
    print(f"Exact coefficient bounds: {pairs} function–degree-pair cases; "
          "degree-four witness, degrees 2–32 for its midpoint obstruction, "
          "and the quartic midpoint-correction surplus.")


if __name__ == '__main__':
    check()
