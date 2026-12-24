# SPDX-License-Identifier: Apache-2.0
"""Exact finite checks of (T5), (C1) and the rates used in (C4).

Run with python3.11 -IB -W error check.py. Indices are zero-based, j is
a prefix length. These diagnostics do not test the asymptotic bounds.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product

SIGNS = (-1, 1)


def swap(x, i, k):
    y = list(x)
    y[i], y[k] = y[k], y[i]
    return tuple(y)


def ring(x, i):
    """Return post-state and output mark (zero for a bulk exchange)."""
    try:
        return swap(x, i, x.index(-x[i], i + 1)), 0
    except ValueError:
        return x[:i] + (-x[i],) + x[i + 1:], x[i]


def check_paths():
    paths = steps = 0
    for n in range(1, 6):
        words = list(product(SIGNS, repeat=2*n))
        for b, j in product(range(1, n+1), repeat=2):
            seen = set()
            counts = Counter()
            for x in words:
                for i in range(max(0, j-b), j):
                    a = x[i]
                    if any(t != a for t in x[i+1:j]):
                        continue
                    targets = [k for k in range(j, j+b) if x[k] == -a]
                    for d, k in enumerate(targets, 1):
                        z, u = x, i
                        for v in targets[:d]:
                            key = (a, z, u)
                            assert (key, k) not in seen
                            seen.add((key, k))
                            counts[key] += 1
                            assert counts[key] <= b and abs(u+1-j) <= b
                            start = u if u < j else max(h for h in range(j) if z[h] == -a)
                            assert start == i and swap(z, start, u) == x
                            y, mark = ring(z, u)
                            assert not mark and z[u] == a and y == swap(z, u, v)
                            z, u = y, v
                            steps += 1
                        assert z == swap(x, i, k) and d <= b
                        paths += 1
    assert (paths, steps) == (66834, 111640)
    print(f"PASS T5, n=1..5: {paths} paths, {steps} directed steps")


def stationary(states, events):
    """Solve the transposed balance equations with one normalization row."""
    size = len(states)
    rows = {x: [F(0)] * (size+1) for x in states}
    for i, x in enumerate(states):
        for y, rate, _ in events[x]:
            rows[x][i] -= rate
            rows[y][i] += rate
    matrix = list(rows.values())
    matrix[-1] = [F(1)] * (size+1)
    for i in range(size):
        k = next(k for k in range(i, size) if matrix[k][i])
        matrix[i], matrix[k] = matrix[k], matrix[i]
        pivot = [v / matrix[i][i] for v in matrix[i]]
        matrix[i] = pivot
        for k, row in enumerate(matrix):
            if k != i and row[i]:
                matrix[k] = [v - row[i]*w for v, w in zip(row, pivot)]
    return dict(zip(states, (row[-1] for row in matrix)))


def check_laws(s):
    p = 1 / (1+s)
    prev = {(): F(1)}
    total = 0
    for n in range(1, 6):
        states = list(product(SIGNS, repeat=n))
        pi = {x: p**x.count(1) * (1-p)**x.count(-1) for x in states}
        events = {x: [] for x in states}
        for x in states:
            for i, a in enumerate(x):
                y, mark = ring(x, i)
                events[x].append((y, s*s if a == 1 else F(1), mark))
        nu = stationary(states, events)
        assert min(nu.values()) > 0 and sum(nu.values()) == 1
        assert all(sum(nu[x+(a,)] for a in SIGNS) == prev[x] for x in prev)
        prev = nu
        f = {x: nu[x]/pi[x] for x in states}
        for law in (nu, pi):
            if law is pi:  # Add both input streams, including passing marks.
                for x in states:
                    for a in SIGNS:
                        if -a in x:
                            i = x.index(-a)
                            events[x].append((x[:i] + (a,) + x[i+1:], s, 0))
                        else:
                            events[x].append((x, s, a))
            balance, reverse = Counter(), Counter()
            for x in states:
                for y, rate, mark in events[x]:
                    flux = law[x] * rate
                    balance[x] -= flux
                    balance[y] += flux
                    if mark:
                        reverse[y, mark] += flux/law[y]
            assert not any(balance.values())
            for y in states:
                for a in SIGNS:
                    expected = s
                    if law is nu:
                        expected = F(0)
                        if -a in y:
                            i = n-1-y[::-1].index(-a)
                            x = y[:i] + (a,) + y[i+1:]
                            expected = s*f[x]/f[y]
                    assert reverse[y, a] == expected
                if law is nu:
                    assert sum(reverse[y, a] for a in SIGNS) <= n
        total += len(states)
    print(f"PASS s={s}, n=1..5: {total} states, anchored and product balance,"
          " prefix consistency, reversed marks")


if __name__ == "__main__":
    check_paths()
    for parameter in (F(1, 2), F(1)):
        check_laws(parameter)
