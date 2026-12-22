#!/usr/bin/env python3
"""Score of the published constructions at small k, by sorting exact integer subset sums.
farilyaz STRUCTURED.md: weights b*R (b in B) and 2R - 3*2^i (0 <= i < m), m = k - |B|, R = 2^m.
Foundation-0/math0 fibonacci.md gives counts D_m for k = m + 5 directly; we quote 142 (k=10)."""
def score(w):
    s = [(0, 0)]
    for i, x in enumerate(w):
        s += [(a + x, m | 1 << i) for a, m in s]
    s.sort()
    assert len({a for a, _ in s}) == len(s), "tie"
    return sum(not (s[i][1] & s[i + 1][1]) for i in range(len(s) - 1))
for k in range(9, 14):
    row = []
    for B in [(1, 2, 4), (1, 4, 6, 8)]:
        m = k - len(B); R = 2 ** m
        row.append(score([b * R for b in B] + [2 * R - 3 * 2 ** i for i in range(m)]))
    print(f"k={k}: B=(1,2,4) -> {row[0]},  B=(1,4,6,8) -> {row[1]}")
