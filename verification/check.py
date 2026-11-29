"""Exact arithmetic certificates derived from ordered pairs of sampled points."""
from fractions import Fraction
from itertools import combinations, product

POINTS = range(4)
DISTANCE = ((0, 110, 140, 170), (110, 0, 171, 141),
            (140, 171, 0, 111), (170, 141, 111, 0))


def winner(x, a, b):
    return a if DISTANCE[x][a] >= DISTANCE[x][b] else b


def kernel(p):
    matrix = [[Fraction(0) for _ in POINTS] for _ in POINTS]
    for x, a, b in product(POINTS, repeat=3):
        matrix[x][winner(x, a, b)] += p[a] * p[b]
    return matrix


def apply(row, matrix):
    return [sum(row[x] * matrix[x][y] for x in POINTS) for y in POINTS]


def main():
    assert all(DISTANCE[x][x] == 0 for x in POINTS)
    distances = [DISTANCE[x][y] for x, y in combinations(POINTS, 2)]
    assert min(distances) > 0 and len(set(distances)) == 6
    assert all(DISTANCE[i][j] == DISTANCE[j][i] for i, j in product(POINTS, repeat=2))
    assert all(DISTANCE[i][k] <= DISTANCE[i][j] + DISTANCE[j][k]
               for i, j, k in product(POINTS, repeat=3))
    assert all(sorted(POINTS, key=lambda y: DISTANCE[x][y]) ==
               sorted(POINTS, key=lambda y: x ^ y) for x in POINTS)
    assert all(sum(winner(x, a, b) == a for x in POINTS) == 2
               for a, b in combinations(POINTS, 2))
    print("Metric: 6 distinct distances; every candidate pair splits 2:2.")
    for a in [Fraction(i, 10) for i in range(1, 5)]:
        b = Fraction(1, 2) - a
        p = [a, b, b, a]
        assert apply(p, kernel(p)) == p
    print("Fixed line: four exact roots for every stationarity residual of degree at most 3.")
    uniform = [Fraction(1, 4)] * 4
    matrix = kernel(uniform)
    for d, multiplier in enumerate([Fraction(2, 3), Fraction(4, 5), Fraction(1)], start=1):
        h = [1 if y in (0, d) else -1 for y in POINTS]
        w = [multiplier * a for a in h]
        assert [a - b for a, b in zip(w, apply(w, matrix))] == h
        print(f"Character {d}: stationary derivative multiplier {multiplier}.")


if __name__ == "__main__":
    main()
