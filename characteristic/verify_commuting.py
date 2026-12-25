# SPDX-License-Identifier: Apache-2.0
"""Finite exact diagnostics for commuting.md and exchange.md, using integer arithmetic."""

from collections import Counter, defaultdict
from itertools import product


def swap(x, i, j):
    y = list(x)
    y[i], y[j] = y[j], y[i]
    return tuple(y)


def moves(x, kind):
    """Off-diagonal moves and signed transports on the labeled sites."""
    direction = 1 if kind in ("P", "Qadj") else -1
    sign = 1 if kind in ("P", "T") else -1
    for i, bit in enumerate(x):
        if 2*bit-1 == sign:
            for d in range(1, len(x)):
                j = (i+direction*d) % len(x)
                if x[j] != bit:
                    yield swap(x, i, j), sign*direction*d
                    break
                if kind == "T":
                    break


def tilted(x, kind):
    out = Counter(moves(x, kind))
    out[x, 0] = -sum(out.values())
    return out


def compose(x, a, b):
    """A row of tilted A times tilted B, indexed by state and Laurent power."""
    row = Counter()
    for (y, d), c in a[x].items():
        for (z, e), f in b[y].items():
            row[z, d+e] += c*f
    return row


def verify_moves(states):
    generators = {kind: {x: tilted(x, kind) for x in states}
                  for kind in ("P", "Q", "T", "Qadj")}
    for x in states:
        for (y, d), c in generators["Q"][x].items():
            if c != generators["Qadj"][y][x, -d]:
                raise ArithmeticError(("adjoint", x, y, d))
        for kind in ("P", "Q"):
            a, b = generators[kind], generators["T"]
            if compose(x, a, b) != compose(x, b, a):
                raise ArithmeticError(("tilted commutator", kind, x))
    return 2*len(states)


def verify_responses(states):
    """Check (E2) after j independently uniform left TASEP bond attempts.

    Conditional on j clocks in continuous time, the sequence has exactly this law.
    Group by the exterior and half counts, comparing the largest possible
    one-site response with the smallest possible full interval response.
    """
    L = len(states[0])
    choices = {x: tuple((swap(x, i-1, i), -1) if x[i-1] < x[i] else (x, 0)
                        for i in range(L)) for x in states}
    current = {x: 0 for x in states}
    denom = 1
    tested = 0
    for _ in range(13):
        for l in range(1, L//2+1):
            a, i, b = 0, l-1, 2*l-1
            single, block = defaultdict(list), defaultdict(list)
            for x in states:
                key = (x[b+1:], sum(x[:l]), sum(x[l:b+1]))
                for u, v, group in ((i, i+1, single), (a, b, block)):
                    if x[u] < x[v]:
                        value = (v-u)*denom-current[swap(x, u, v)]+current[x]
                        if not 0 <= value <= L*denom:
                            raise ArithmeticError(("range", x, u, v))
                        group[key].append(value)
            for key, values in single.items():
                if max(values) > min(block[key]):
                    raise ArithmeticError(("averaged interval comparison", key))
                tested += len(values)*len(block[key])
        current = {x: sum(denom*d+current[y] for y, d in choices[x])
                   for x in states}
        denom *= L
    return tested


def check_site():
    """Order transfer at one site, with an old or new input witness."""
    changes = same = 0
    for x, y, sign in product((0, 1), (0, 1), (-1, 1)):
        prior = x-y
        for kind in ("clock", "both", "left", "right"):
            a, b = x, y
            incoming = 0
            if kind == "clock":
                a = b = (1-sign)//2
            else:
                if kind in ("both", "left"):
                    a = (1+sign)//2
                    incoming -= sign
                if kind in ("both", "right"):
                    b = (1+sign)//2
                    incoming += sign
            after = incoming+a-b
            if after == prior:
                same += 1
            else:
                if after not in (0, incoming):
                    raise ArithmeticError(("order", x, y, sign, kind))
                changes += 1
    print("Local difference updates / changed and unchanged:", changes, same)



def main():
    check_site()
    rows = responses = 0
    for L in range(3, 10):
        states = list(product((0, 1), repeat=L))
        rows += verify_moves(states)
        responses += verify_responses(states)
    print("Tilted commutator rows:", rows)
    print("Conditional response pairs:", responses)


if __name__ == "__main__":
    main()
