"""Illustration only (not evidence): primes of K = Q(sqrt 14) at which the fundamental unit
eps = 15 + 4 sqrt 14 generates (O_K/p)^*.

For split rational primes q (Legendre symbol (14/q) = 1, q odd, q != 7) we take p = (q, sqrt14 - s)
with s^2 = 14 mod q; then O_K/p = F_q and eps maps to 15 + 4s.  The two primes above q give
eps and eps' = eps^{-1}, which have the same order.  The script counts split q <= X for which
15 + 4s is a primitive root mod q, and reports the proportion among split primes, also by q mod 8.
Exact integer arithmetic, stdlib only; no assert statements (python -O safe).  Exit code 1 if the
self-checks fail.
"""
import sys

def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if sieve[i]]

def sqrt_mod(a, q):
    a %= q
    if pow(a, (q - 1) // 2, q) != 1:
        return None
    if q % 4 == 3:
        return pow(a, (q + 1) // 4, q)
    s, e = q - 1, 0
    while s % 2 == 0:
        s //= 2; e += 1
    z = 2
    while pow(z, (q - 1) // 2, q) != q - 1:
        z += 1
    m, c, t, r = e, pow(z, s, q), pow(a, s, q), pow(a, (s + 1) // 2, q)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % q; i += 1
        b = pow(c, 1 << (m - i - 1), q)
        m, c, t, r = i, b * b % q, t * b * b % q, r * b % q
    return r

def prime_factors(n, small):
    out = []
    for p in small:
        if p * p > n:
            break
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
    if n > 1:
        out.append(n)
    return out

def is_primitive(g, q, small):
    if g % q == 0:
        return False
    return all(pow(g, (q - 1) // f, q) != 1 for f in prime_factors(q - 1, small))

def main():
    X = int(sys.argv[1]) if len(sys.argv) > 1 else 2_000_000
    ok = True
    # self-checks: eps is a unit (15^2 - 14*16 = 1); 3 is a primitive root mod 7, 2 is not mod 7
    if 15 * 15 - 14 * 16 != 1:
        ok = False
    small = primes_upto(int(X ** 0.5) + 2)
    if not is_primitive(3, 7, small) or is_primitive(2, 7, small):
        ok = False
    split = prim = 0
    by8 = {}
    for q in primes_upto(X):
        if q in (2, 7):
            continue
        s = sqrt_mod(14, q)
        if s is None:
            continue
        if (s * s - 14) % q != 0:
            ok = False
        split += 1
        g = (15 + 4 * s) % q
        good = is_primitive(g, q, small)
        prim += good
        t = by8.setdefault(q % 8, [0, 0]); t[0] += 1; t[1] += good
    print(f"X = {X}: split primes {split}, eps primitive at {prim} ({prim / split:.4f})")
    for r in sorted(by8):
        n, g = by8[r]
        print(f"  q = {r} mod 8: {g}/{n} = {g / n:.4f}")
    if not ok or prim == 0:
        print("self-check FAILED"); sys.exit(1)
    print("self-checks passed")

if __name__ == "__main__":
    main()
