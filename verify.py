#!/usr/bin/env python3
"""Independent checker for the lower bounds on g(k), Erdos Problem #1100 (iii).

g(k) = max number of i with gcd(d_i, d_{i+1}) = 1, where d_1 < ... < d_{2^k} are the
divisors of a squarefree n with exactly k prime factors.  A witness n gives g(k) >= tau_perp(n).

This script uses only the Python standard library and exact integers:
  1. each claimed prime is checked prime (deterministic Miller-Rabin below 3.3e24; above that,
     Pocklington's criterion with a certificate (q, a) stored in witnesses.json);
  2. the primes are distinct, so n is squarefree with omega(n) = k;
  3. all 2^k divisors are formed as integers, sorted, and gcd is computed on every adjacent pair.
Controls: known small values must be reproduced, and corrupted witnesses must be rejected.
Run:  python3 -I verify.py      (prints PASS or raises AssertionError)
"""
from math import gcd, prod
import json, sys, os

def is_prime(n):
    if n < 2: return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
    for p in small:
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    assert n < 3317044064679887385961981
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def tau_perp(n):
    """Count coprime consecutive divisor pairs of n by trial division (independent of the prime list)."""
    divs = sorted(d for d in range(1, n + 1) if n % d == 0) if n < 10**7 else None
    return sum(gcd(a, b) == 1 for a, b in zip(divs, divs[1:]))

def tau_perp_from_primes(ps):
    divs = [1]
    for p in ps:
        divs += [d * p for d in divs]
    divs.sort()
    assert len(divs) == 2 ** len(ps) and len(set(divs)) == len(divs)
    assert divs[-1] == prod(ps)
    return sum(gcd(a, b) == 1 for a, b in zip(divs, divs[1:]))

LIMIT = 3317044064679887385961981   # Miller-Rabin with the 13 bases below is deterministic for n < LIMIT

def is_prime_cert(n, cert):
    """n < LIMIT: deterministic Miller-Rabin. n >= LIMIT: Pocklington's criterion with the given
    certificate (q, a): q is a prime (checked, q < LIMIT) dividing n-1 with q*q > n,
    a^(n-1) = 1 mod n and gcd(a^((n-1)/q) - 1, n) = 1.  Together these prove n prime."""
    if n < LIMIT:
        return is_prime(n)
    c = cert.get(str(n))
    if c is None: return False
    q, a = int(c["q"]), int(c["a"])
    return (q < LIMIT and is_prime(q) and (n - 1) % q == 0 and q * q > n
            and pow(a, n - 1, n) == 1 and gcd(pow(a, (n - 1) // q, n) - 1, n) == 1)

def check(ps, claim, cert={}):
    assert all(is_prime_cert(p, cert) for p in ps), "non-prime factor or bad certificate"
    assert len(set(ps)) == len(ps), "repeated prime"
    got = tau_perp_from_primes(ps)
    assert got == claim, f"claimed {claim}, counted {got}"
    return got

# --- controls ---------------------------------------------------------------------------
# positive: values known exactly (g(3..7) = 4, 7, 13, 22, 38), cross-checked by brute-force divisors where small
for n, v in [(30, 4), (210, 7), (14630, 13), (4405245, 22)]:
    assert tau_perp(n) == v
for ps, v in [([2, 3, 5], 4), ([2, 3, 5, 7], 7), ([2, 5, 7, 11, 19], 13)]:
    assert check(ps, v) == v and tau_perp(prod(ps)) == v
# negative: a composite, a repeated prime and a wrong count must all be rejected
for bad in ([[2, 3, 9], 4], [[2, 3, 3], 3], [[2, 3, 5], 5]):
    try: check(*bad); raise SystemExit("control FAILED: bad witness accepted " + str(bad))
    except AssertionError: pass

# --- witnesses --------------------------------------------------------------------------
W = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "witnesses.json")))
for w in W:
    ps, claim = [int(p) for p in w["primes"]], w["coprime_pairs"]   # stored as strings: exact in any JSON reader
    cert = w.get("pocklington", {})
    check(ps, claim, cert)
    if cert:   # control: a corrupted certificate must be rejected
        p0 = next(iter(cert)); bad = {p0: {"q": str(int(cert[p0]["q"]) + 2), "a": cert[p0]["a"]}}
        try: check(ps, claim, bad); raise SystemExit("control FAILED: bad certificate accepted")
        except AssertionError: pass
    # corrupt the witness: replace the largest prime by the next prime; the count must change or the
    # check must still be exact (we only require that the checker recomputes, not trusts, the claim)
    if max(ps) + 1000 < LIMIT:
        q = max(ps) + 2
        while not is_prime(q): q += 2
        alt = sorted(ps)[:-1] + [q]
        if tau_perp_from_primes(alt) != claim:
            try: check(alt, claim); raise SystemExit("control FAILED: corrupted witness accepted")
            except AssertionError: pass
    print(f"k = {len(ps):2d}: n = {prod(ps)} has {claim} coprime consecutive divisor pairs  => g({len(ps)}) >= {claim}")
print("PASS")
