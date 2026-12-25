# SPDX-License-Identifier: Apache-2.0
"""Exact short-time tests of the finite marked models. No asymptotic tests."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product


def events(x, s):
    for i in range(-1, len(x)):
        for sign in (-1, 1):
            if i >= 0 and x[i] != sign:
                continue
            r = s if i < 0 else (s*s if sign == 1 else F(1))
            y = list(x)
            if i >= 0:
                y[i] *= -1
            out = sign
            for j in range(i+1, len(y)):
                if y[j] == -sign:
                    y[j] = sign
                    out = 0
                    break
            yield tuple(y), r, sign if i < 0 else 0, out


def checks(n, s):
    p = 1/(1+s)
    chi = p*(1-p)
    xs = list(product((-1, 1), repeat=n))
    pi = {x: p**x.count(1)*(1-p)**x.count(-1) for x in xs}
    transitions = {x: list(events(x, s)) for x in xs}
    direct, backward = defaultdict(F), defaultdict(F)
    for x in xs:
        for y, rate, a, b in transitions[x]:
            direct[x, y, a, b] += pi[x]*rate
            backward[y[::-1], x[::-1], b, a] += pi[x]*rate
    assert direct == backward

    # Use the total rate of both clocks per site and both inputs. At each step the input score gets
    # a symmetric {-1,0,1} increment independent of the starting state.
    H = n*(1+s*s)+2*s
    kernel = {}
    for x in xs:
        moves = [(y, r/H, a, b) for y, r, a, b in transitions[x]]
        moves.append((x, 1-sum(w for _, w, _, _ in moves), 0, 0))
        assert all(w >= 0 for _, w, _, _ in moves)
        kernel[x] = moves

    # Uniformization fixes the number of potential events. This conditions
    # a continuous-time path, so check the covariance and curvature at
    # each number by separate weighted sums.
    law = {(x.count(1), x, 0): pi[x] for x in xs}
    for steps in range(5):
        ez2 = ezx = curv = F()
        for (start, x, y), w in law.items():
            z = x.count(1)-n*p-y
            score = start-n*p+y
            ez2 += w*z*z
            ezx += w*z*(start-n*p)
            curv += w*z*score**2
        assert ez2 == 2*ezx+2*s*steps/H-chi*n
        assert curv == n*chi*(1-2*p)
        if steps < 4:
            following = defaultdict(F)
            for (start, x, y), w in law.items():
                for end, r, a, _ in kernel[x]:
                    following[start, end, y+a] += w*r
            law = following

    # Gluing at a fixed intermediate time in the uniformized chain.
    # Integrate the independent resampling law as a polynomial in rho
    # via the Walsh coefficients of the discrete gradients.
    def evolve(g, count, reverse):
        for _ in range(count):
            if reverse:
                g = {x: sum(w*g[y[::-1]] for y, w, _, _ in kernel[x[::-1]]) for x in xs}
            else:
                g = {x: sum(w*g[y] for y, w, _, _ in kernel[x]) for x in xs}
        return g

    def gradient(g, i, subset):
        return sum(pi[x]*(g[x[:i]+(1,)+x[i+1:]]-g[x[:i]+(-1,)+x[i+1:]]) *
                   chi_basis[subset][x] for x in xs)

    chi_basis = {0: dict.fromkeys(xs, F(1))}
    for mask in range(1, 1 << n):
        i = mask.bit_length()-1
        chi_basis[mask] = {x: chi_basis[mask ^ (1 << i)][x]*((x[i]+1)//2-p)
                           for x in xs}
    f = {x: (x[0]+1)//2-p for x in xs}
    g = {x: (x[-1]+1)//2-p for x in xs}
    end = evolve(g, 5, False)
    left = evolve(f, 2, True)
    right = evolve(g, 3, False)
    glued = F()
    for i in range(n):
        term = F()
        for mask in chi_basis:
            if mask & (1 << i):
                continue
            degree = mask.bit_count()
            term += gradient(left, i, mask)*gradient(right, i, mask)/(
                (degree+1)*chi**degree)
        assert term >= 0
        glued += chi*term
    assert glued == sum(pi[x]*f[x]*end[x] for x in xs)


if __name__ == "__main__":
    for length in range(1, 6):
        for parameter in (F(1, 3), F(2, 3), F(1)):
            checks(length, parameter)
    print("PASS 15 marked models, 75 uniformized score tests, 15 covariance gluings")
