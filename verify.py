"""Finite exceptional cases, independent exact resistor and adaptive checks."""
from functools import lru_cache
from itertools import combinations, permutations, product
from fractions import Fraction

def pairs(n):
    return tuple(combinations(range(n), 2))

def balanced_patterns(n):
    # Mutually crossing chords on 2r chosen vertices must match opposite ranks.
    for count in range(0, n + 1, 2):
        for s in combinations(range(n), count):
            yield frozenset(zip(s[:count // 2], s[count // 2:]))

def resistance(n, weights, pair, fault):
    # Walk the surviving path, not the interval membership rule.
    a, b = pair
    for delta in (1, -1):
        pos, total = a, 0
        while pos != b:
            edge = pos if delta == 1 else (pos - 1) % n
            if edge == fault:
                break
            total += weights[edge]
            pos = (pos + delta) % n
        else:
            return total
    raise AssertionError("Cycle minus one edge is connected")

def valid(n, queries):
    signatures = {tuple(a <= f < b for a, b in queries) for f in range(n)}
    return len(signatures) == n

def block_witness(n, banned):
    k = (n + 1) // 2
    for p in permutations(range(k)):
        if any(set(p[:j]) == set(range(k-j, k)) for j in range(1, k)):
            continue
        qs = tuple((a, min(n-1, b+k)) for b, a in enumerate(p))
        if not banned.intersection(qs):
            assert valid(n, qs)
            return qs
    return None

def small_optimum(n, banned):
    allowed = tuple(q for q in pairs(n) if q not in banned)
    for size in range((n + 1) // 2, n):
        for qs in combinations(allowed, size):
            if valid(n, qs):
                return size
    raise AssertionError("Every case has a feasible strategy")

def expected(n, banned):
    opp = {(i, i+n//2) for i in range(n//2)}
    return (n+1)//2 + int((n == 4 and bool(banned & opp)) or
                            (n == 6 and opp <= banned))

def adaptive_optimum(n, w):
    measurements = [tuple(resistance(n, w, q, i) for i in range(n)) for q in pairs(n)]
    masks = {sum(1 << i for i in range(n) if row[i] == v)
             for row in measurements for v in set(row)}
    @lru_cache(None)
    def solve(c):
        if c.bit_count() <= 1:
            return 0
        return 1 + min(max(solve(c & m), solve(c & ~m))
                       for m in masks if c & m and c & ~m)
    return solve((1 << n) - 1)

def exact_check(qs, n, w):
    healthy = []
    for a, b in qs:
        r, s = sum(w[a:b]), sum(w)-sum(w[a:b])
        healthy.append(Fraction(r*s, r+s))
    vectors = {tuple(resistance(n, w, q, f) for q in qs) for f in range(n)}
    assert len(vectors) == n and tuple(healthy) not in vectors

for n in range(3, 10):
    patterns = list(balanced_patterns(n))
    assert len(patterns) == 2**(n-1)
    for banned in patterns:
        if n <= 6:
            assert small_optimum(n, banned) == expected(n, banned), (n, banned)
        else:
            assert block_witness(n, banned), (n, banned)
    print(f"n={n}: all {len(patterns)} balanced-chord patterns checked")

for n in range(3, 9):
    for w in product((1, 2), repeat=n):
        banned = frozenset((a,b) for a,b in pairs(n) if 2*sum(w[a:b]) == sum(w))
        if n <= 6:
            k = expected(n, banned)
            qs = next(s for s in combinations([q for q in pairs(n) if q not in banned],k) if valid(n,s))
        else:
            qs = block_witness(n,banned)
        exact_check(qs,n,w)
        periodic = n % 2 == 0 and w[:n//2] == w[n//2:]
        target = 1 + (n//2).bit_length() if periodic else (n-1).bit_length()
        assert adaptive_optimum(n,w) == target,(n,w,target)
print("Exact path-resistance and adaptive decision-tree checks passed for all 504 {1,2}-weighted cycles of sizes 3–8.")
