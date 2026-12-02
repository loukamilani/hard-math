#!/usr/bin/env python3
"""
verify.py -- exact-integer checks for the note "Four OEIS conjectures on A386381
and the Euler zigzag numbers: proofs" (README.md in this folder).

The program recomputes the sequences from their OEIS definitions

    A386363  T(0,0) = 1; T(n,0) = 0, T(n,1) = T(n-1,n-1),
             T(n,k) = T(n,k-1) + (n-2)*T(n-1,n-k)   (1 < k <= n)
    A386381  a(n) = T(n,n)
    A000111  E(n): e.g.f. sec(x) + tan(x)
    A060818  2^(n - binary weight of n)
    A402435  defined by the program in the OEIS entry

and then checks, with exact integer / rational arithmetic, every lemma and
theorem of the note in a finite range.  Nothing here is a proof; the checks
only guard against slips in the written proofs.

Usage:   python3 verify.py [--quick] [--bfiles DIR]

  --quick       smaller ranges (about 15 seconds)
  --bfiles DIR  also compare with OEIS b-files found in DIR (b386381.txt,
                b000111.txt, b386363.txt, b060818.txt); optional.

Only the Python standard library is needed.  If sympy is installed, one
additional symbolic check (the operator identity of Theorem A, Step 1) is run.
"""

import argparse
import os
import random
import sys
import time
from fractions import Fraction
from itertools import accumulate
from math import comb, factorial, gcd

# --------------------------------------------------------------------------
# small helpers
# --------------------------------------------------------------------------


def v2(n):
    """2-adic valuation of a nonzero integer."""
    n = abs(n)
    return (n & -n).bit_length() - 1


def v2q(q):
    """2-adic valuation of a nonzero rational."""
    return v2(q.numerator) - v2(q.denominator)


def s2(n):
    """binary digit sum"""
    return bin(n).count("1")


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
    return [i for i in range(n + 1) if sieve[i]]


def euler_phi(n):
    result, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            result -= result // p
        p += 1
    if m > 1:
        result -= result // m
    return result


def falling(n, j):
    r = 1
    for t in range(j):
        r *= n - t
    return r


class Log:
    def __init__(self):
        self.failed = 0
        self.t0 = time.time()

    def section(self, title):
        print()
        print("=" * 78)
        print(title)
        print("=" * 78)
        sys.stdout.flush()

    def check(self, ok, text):
        if not ok:
            self.failed += 1
        print("[%s] %s" % ("ok" if ok else "FAIL", text))
        sys.stdout.flush()

    def info(self, text):
        print("       " + text)
        sys.stdout.flush()


LOG = Log()

# --------------------------------------------------------------------------
# the sequences, from their definitions
# --------------------------------------------------------------------------


def kurkov_rows(nmax, keep):
    """Rows of A386363 from the defining recurrence.  Returns (a, rows) where
    a[n] = T(n,n) for n <= nmax and rows[n] is the full row for n <= keep."""
    row = [1]
    a = [1]
    rows = [row]
    for n in range(1, nmax + 1):
        prev = row
        row = [0, prev[n - 1]]
        c = n - 2
        for k in range(2, n + 1):
            row.append(row[k - 1] + c * prev[n - k])
        a.append(row[n])
        if n <= keep:
            rows.append(row)
    return a, rows


def zigzag(nmax):
    """E(0..nmax) by Seidel's boustrophedon triangle (Entringer numbers).
    The result is checked against the defining e.g.f. below."""
    row = [1]
    e = [1]
    for _ in range(nmax):
        row = list(accumulate(reversed(row), initial=0))
        e.append(row[-1])
    return e


def a402435(n):
    """The defining program of A402435 (transcribed from the entry)."""
    if n & 1:
        return 1 + s2(n)
    r = n & 15
    if r in (0, 2, 8, 10):
        return 3 if n else 1
    if r in (4, 12):
        return 2
    if r == 6:
        return 0
    return 1


OEIS_A386381 = [
    1, 1, 1, 2, 8, 56, 640, 10960, 264640, 8581760, 360331520, 19031302400,
    1235451750400, 96722377139200, 8988790940876800, 978442125179648000,
    123324448870740377600, 17820979140159760793600,
    2926936219425738642227200, 542215853077506417192140800,
    112527512540808439576566169600,
]
OEIS_A386363 = [
    1, 0, 1, 0, 1, 1, 0, 1, 2, 2, 0, 2, 6, 8, 8, 0, 8, 32, 50, 56, 56, 0, 56,
    280, 480, 608, 640, 640, 0, 640, 3840, 6880, 9280, 10680, 10960, 10960, 0,
    10960, 76720, 140800, 196480, 237760, 260800, 264640, 264640, 0, 264640,
    2117120, 3942720, 5607040, 6982400, 7968000, 8505040, 8581760, 8581760,
]
OEIS_A000111 = [
    1, 1, 1, 2, 5, 16, 61, 272, 1385, 7936, 50521, 353792, 2702765, 22368256,
    199360981, 1903757312, 19391512145, 209865342976, 2404879675441,
    29088885112832, 370371188237525, 4951498053124096,
]
OEIS_A060818 = [
    1, 1, 2, 2, 8, 8, 16, 16, 128, 128, 256, 256, 1024, 1024, 2048, 2048,
    32768, 32768, 65536, 65536, 262144, 262144, 524288, 524288, 4194304,
    4194304, 8388608, 8388608, 33554432, 33554432, 67108864, 67108864,
    2147483648, 2147483648, 4294967296,
]
OEIS_A402435 = [
    1, 2, 3, 3, 2, 3, 0, 4, 3, 3, 3, 4, 2, 4, 1, 5, 3, 3, 3, 4, 2, 4, 0, 5, 3,
    4, 3, 5, 2, 5, 1, 6, 3, 3, 3, 4, 2, 4, 0, 5, 3, 4, 3, 5, 2, 5, 1, 6, 3, 4,
    3, 5, 2, 5, 0, 6, 3, 5, 3, 6, 2, 6, 1, 7, 3, 3, 3, 4, 2, 4, 0, 5, 3, 4, 3,
    5, 2, 5, 1, 6, 3, 4, 3, 5, 2, 5, 0, 6,
]
OEIS_A402436 = [
    1, 0, 1, 0, 1, 1, 0, 2, 4, 2, 0, 8, 18, 18, 12, 0, 56, 128, 144, 192, 120,
    0, 640, 1400, 1600, 2400, 3000, 1920, 0, 10960, 23040, 25200, 38400,
    54000, 69120, 43920, 0, 264640, 537040, 564480, 823200, 1176000, 1693440,
    2152080, 1370880,
]


def read_bfile(path):
    out = []
    with open(path, "r", encoding="ascii", errors="replace") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            assert int(parts[0]) == len(out), "b-file index out of order"
            out.append(int(parts[1]))
    return out


# --------------------------------------------------------------------------
# Gaussian rationals as pairs (re, im) of Fractions
# --------------------------------------------------------------------------


def gmul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def gadd(u, v):
    return (u[0] + v[0], u[1] + v[1])


def gscale(t, u):
    return (t * u[0], t * u[1])


def gpow(u, n):
    r = (Fraction(1), Fraction(0))
    for _ in range(n):
        r = gmul(r, u)
    return r


G0 = (Fraction(0), Fraction(0))
G1 = (Fraction(1), Fraction(0))
GI = (Fraction(0), Fraction(1))
GMI = (Fraction(0), Fraction(-1))


def eulerian_A(c, nmax):
    """A_n(c), n <= nmax, defined by 1/(1 - c e^z) = sum A_n(c) z^n/n!, from
    (1 - c) A_n = [n = 0] + c * sum_{k<n} binom(n,k) A_k and 1/(1-c) = (1+c)/2
    (valid for c = i or -i)."""
    inv = gscale(Fraction(1, 2), gadd(G1, c))
    assert gmul(inv, gadd(G1, gscale(-1, c))) == G1
    A = []
    for n in range(nmax + 1):
        acc = G1 if n == 0 else G0
        t = G0
        for k in range(n):
            t = gadd(t, gscale(comb(n, k), A[k]))
        acc = gadd(acc, gmul(c, t))
        A.append(gmul(inv, acc))
    return A


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--bfiles", default=None)
    args = ap.parse_args()

    if args.quick:
        NA, NE, NE_DEF = 400, 1300, 300
        L0, D1, D2, K2, PP, NS, NO = 80, 120, 150, 600, 600, 100, 60
        PPSUM, NSUM = 60, 30
    else:
        NA = 1500      # a(n) for n <= NA
        NE = 6100      # E(n) for n <= NE
        NE_DEF = 1200  # range of the check of E against its e.g.f.
        L0 = 300       # Lemma 0 convolution for n < L0
        D1 = 300       # Conjecture 1 for d <= D1 (indices <= NA)
        D2 = 500       # Conjecture 2 for d <= D2 ...
        K2 = 2400      # ... and indices <= K2
        PP = 3000      # Theorem 3 for odd prime powers <= PP (indices <= NE)
        NS = 250       # recurrence (S) for n < NS
        NO = 200       # identity (O) for N <= NO
        PPSUM, NSUM = 300, 60   # explicit formula of Theorem 3 (remark after the proof)

    print("verify.py  (python %s)" % sys.version.split()[0])
    print("ranges: a(n) n<=%d; E(n) n<=%d; quick=%s" % (NA, NE, args.quick))

    # ------------------------------------------------------------------ 0
    LOG.section("0. The sequences, recomputed from their definitions")
    t = time.time()
    KEEP = 150 if NA >= 150 else NA
    a, rows = kurkov_rows(NA, KEEP)
    LOG.info("A386363/A386381 up to n = %d computed in %.1f s" % (NA, time.time() - t))
    t = time.time()
    E = zigzag(NE)
    LOG.info("A000111 up to n = %d computed in %.1f s (E(%d) has %d bits)"
             % (NE, time.time() - t, NE, E[NE].bit_length()))

    flat = [x for r in rows[:10] for x in r]
    LOG.check(flat == OEIS_A386363, "A386363 rows 0..9 agree with the OEIS data (55 terms)")
    LOG.check(a[:21] == OEIS_A386381, "A386381(0..20) agrees with the OEIS data")
    LOG.check(E[:22] == OEIS_A000111, "A000111(0..21) agrees with the OEIS data")
    LOG.check([1 << (n - s2(n)) for n in range(35)] == OEIS_A060818,
              "A060818(0..34) = 2^(n - s(n)) agrees with the OEIS data")
    LOG.check([a402435(n) for n in range(88)] == OEIS_A402435,
              "A402435 program reproduces the 88 OEIS terms")
    # E against the definition: cos(x) * egf = 1 + sin(x)
    ok = True
    for n in range(NE_DEF + 1):
        lhs = 0
        for j in range(n // 2 + 1):
            term = comb(n, 2 * j) * E[n - 2 * j]
            lhs += -term if j & 1 else term
        rhs = 1 if n == 0 else (0 if n % 2 == 0 else (1 if n % 4 == 1 else -1))
        if lhs != rhs:
            ok = False
            break
    LOG.check(ok, "E(n) satisfies cos(x)*EGF = 1 + sin(x) coefficientwise, n <= %d "
                  "(definition e.g.f. sec x + tan x)" % NE_DEF)
    # a second, independent definition check: 2 E(n+1) = sum binom(n,k) E(k) E(n-k)
    ok = all(2 * E[n + 1] == sum(comb(n, k) * E[k] * E[n - k] for k in range(n + 1))
             for n in range(1, min(NE_DEF, 400)))
    LOG.check(ok, "2 E(n+1) = sum_k binom(n,k) E(k) E(n-k), 1 <= n < %d (y' = (1+y^2)/2)"
              % min(NE_DEF, 400))
    # A402436 from its definition, and its row sums
    A373433 = [factorial(k) * E[k] for k in range(NA + 2)]
    tri = []
    for n in range(9):
        tri += [0 ** n] + [comb(n - 1, k - 1) ** 2 * A373433[k - 1] * a[n - k + 1]
                           for k in range(1, n + 1)]
    LOG.check(tri == OEIS_A402436, "A402436 rows 0..8 (from its definition) agree with the OEIS data")

    if args.bfiles:
        for name, mine in (("b386381.txt", a), ("b000111.txt", E)):
            p = os.path.join(args.bfiles, name)
            if os.path.exists(p):
                b = read_bfile(p)
                m = min(len(b), len(mine))
                LOG.check(b[:m] == mine[:m], "%s: all %d of %d b-file terms agree" % (name, m, len(b)))
            else:
                LOG.info("%s not found, skipped" % name)
        p = os.path.join(args.bfiles, "b386363.txt")
        if os.path.exists(p):
            b = read_bfile(p)
            flat = [x for r in rows for x in r]
            m = min(len(b), len(flat))
            LOG.check(b[:m] == flat[:m], "b386363.txt: %d of %d b-file terms agree" % (m, len(b)))
        p = os.path.join(args.bfiles, "b060818.txt")
        if os.path.exists(p):
            b = read_bfile(p)
            LOG.check(b == [1 << (n - s2(n)) for n in range(len(b))],
                      "b060818.txt: all %d b-file terms agree" % len(b))

    # ------------------------------------------------------------------ 1
    LOG.section("1. Lemma 0 (reduction to a Seidel-Entringer triangle; convolution)")
    # boundary values and the scaled triangle Q(m,j) = T(m+2,j+1)/m!
    M0 = KEEP - 2
    ok_b = all(rows[m + 1][0] == 0 and rows[m + 2][m + 2] == rows[m + 2][m + 1]
               for m in range(M0 + 1))
    LOG.check(ok_b, "T(m+1,0) = 0 and T(m+2,m+2) = T(m+2,m+1) for 0 <= m <= %d" % M0)
    ok_q = True
    cnt = 0
    Qprev = None
    for m in range(M0 + 1):
        fm = factorial(m)
        Q = [Fraction(rows[m + 2][j + 1], fm) for j in range(m + 1)]
        if Q[0] != Fraction(a[m + 1], fm) or Q[m] != Fraction(a[m + 2], fm):
            ok_q = False
        for j in range(1, m + 1):
            cnt += 1
            if Q[j] != Q[j - 1] + Qprev[m - j]:
                ok_q = False
        Qprev = Q
    LOG.check(ok_q, "Q(m,j) = T(m+2,j+1)/m! satisfies Q(m,j) = Q(m,j-1) + Q(m-1,m-j), "
                    "Q(m,0) = a(m+1)/m!, Q(m,m) = a(m+2)/m!  (m <= %d, %d relations)" % (M0, cnt))
    # boustrophedon theorem for arbitrary left edges
    rng = random.Random(20261202)
    ok = True
    LB = 45
    for trial in range(25):
        alpha = [Fraction(rng.randint(-50, 50), rng.randint(1, 9)) for _ in range(LB + 1)]
        row = [alpha[0]]
        beta = [alpha[0]]
        for m in range(1, LB + 1):
            new = [alpha[m]]
            for j in range(1, m + 1):
                new.append(new[j - 1] + row[m - j])
            row = new
            beta.append(row[m])
        for m in range(LB + 1):
            if beta[m] != sum(comb(m, k) * E[m - k] * alpha[k] for k in range(m + 1)):
                ok = False
    LOG.check(ok, "boustrophedon theorem: right edge = binomial convolution of the left edge "
                  "with E (25 random rational left edges, rows <= %d)" % LB)
    ok = True
    for n in range(L0):
        if a[n + 2] != sum(comb(n, j) ** 2 * A373433[j] * a[n + 1 - j] for j in range(n + 1)):
            ok = False
            break
    LOG.check(ok, "a(n+2) = sum_j binom(n,j)^2 j! E(j) a(n+1-j) for 0 <= n < %d" % L0)
    ok = all(sum(comb(n - 1, k - 1) ** 2 * A373433[k - 1] * a[n - k + 1] for k in range(1, n + 1))
             == a[n + 1] for n in range(1, 120))
    LOG.check(ok, "row sums of A402436: sum_k T(n,k) = A386381(n+1), 1 <= n < 120")

    # ------------------------------------------------------------------ 2
    LOG.section("2. Theorem 2 and Conjecture 1 of A386381")
    ok_id, ok_cg, cnt = True, True, 0
    for n in range(0, 46):
        for r in range(0, 46):
            for j in range(0, 50):
                lhs = comb(n, j) * falling(n, j) - comb(r, j) * falling(r, j)
                rhs = (comb(n, j) + comb(r, j)) * (falling(n, j) - falling(r, j))
                cnt += 1
                if lhs != rhs or comb(n, j) ** 2 * factorial(j) != comb(n, j) * falling(n, j):
                    ok_id = False
    LOG.check(ok_id, "binom(n,j)(n)_j - binom(r,j)(r)_j = [binom(n,j)+binom(r,j)]*[(n)_j-(r)_j] "
                     "(0 <= n,r <= 45, j < 50; %d cases)" % cnt)
    cnt = 0
    for d in range(1, 61):
        for r in range(d):
            for q in range(1, 4):
                n = r + q * d
                for j in range(n + 1):
                    cnt += 1
                    if (comb(n, j) ** 2 * factorial(j) - comb(r, j) ** 2 * factorial(j)) % d:
                        ok_cg = False
    LOG.check(ok_cg, "binom(n,j)^2 j! == binom(r,j)^2 j! (mod d) for n == r (mod d): "
                     "d <= 60, n = r + qd, q <= 3, all j <= n (%d cases)" % cnt)

    DMULT = min(NA // 2 - 1, 749)
    ok, cnt = True, 0
    for d in range(1, DMULT + 1):
        am = [x % d for x in a]
        g = am[d + 1]
        q = 0
        gq = 1 % d
        while d * q + 1 <= NA:
            for s in range(0, d + 1):
                k = d * q + 1 + s
                if k > NA:
                    break
                cnt += 1
                if (am[k] - gq * am[1 + s]) % d:
                    ok = False
            q += 1
            gq = gq * g % d
    LOG.check(ok, "Theorem 2: a(dq+1+s) == a(d+1)^q a(1+s) (mod d), all d <= %d, 0 <= s <= d, "
                  "indices <= %d (%d congruences)" % (DMULT, NA, cnt))
    ok, cnt, zeros = True, 0, 0
    for d in range(1, D1 + 1):
        am = [x % d for x in a]
        for r in range(d):
            seen = False
            for k in range(r, NA + 1, d):
                if seen:
                    cnt += 1
                    if am[k]:
                        ok = False
                elif am[k] == 0:
                    seen = True
                    zeros += 1
    LOG.check(ok, "Conjecture 1: d | a(k) => d | a(k+md), all d <= %d, all k >= 0, k+md <= %d "
                  "(%d first zeros, %d later terms checked)" % (D1, NA, zeros, cnt))
    ok, cnt = True, 0
    for k in range(0, 40):
        d = a[k]
        if d > NA:
            break
        for j in range(k + d, NA + 1, d):
            cnt += 1
            if a[j] % d:
                ok = False
    LOG.check(ok, "'In particular': a(k) | a(k + m a(k)) for all k with a(k) <= %d "
                  "(k <= 6; %d instances)" % (NA, cnt))
    ok, cnt, fails = True, 0, []
    for d in range(1, D1 + 1):
        am = [x % d for x in a]
        coprime = gcd(a[d + 1], d) == 1
        constant = True
        for r in range(d):
            pattern = set(am[k] == 0 for k in range(r if r >= 1 else d, NA + 1, d))
            if len(pattern) > 1:
                constant = False
        if coprime:
            cnt += 1
            if not constant:
                ok = False
        elif not constant:
            fails.append(d)
    LOG.check(ok, "converse of Conjecture 1 holds for k >= 1 whenever gcd(a(d+1), d) = 1 "
                  "(%d such d <= %d, indices <= %d)" % (cnt, D1, NA))
    LOG.info("d <= %d for which the converse visibly fails in this range (%d values): %s ..."
             % (D1, len(fails), fails[:12]))
    bad = [p for p in primes_upto(NA - 1) if a[p + 1] % p == 0]
    LOG.info("primes p < %d with p | a(p+1) (where the converse can fail): %s" % (NA, bad))
    LOG.check(a[1] % 2 == 1 and a[3] % 2 == 0, "converse fails for d = 2, k = 1: a(1) = 1, a(3) = 2")
    LOG.check(a[6] == 640 and all(a[n] % 5 == 0 for n in range(6, NA + 1)),
              "a(6) = 640 and 5 | a(n) for all 6 <= n <= %d (converse fails for d = 5, k = 1)" % NA)
    LOG.check(a[2] % 2 == 1 and a[0] == 1, "the multiplicative form fails at k = 0 (d = 2): "
                                         "a(2) = 1 is not == a(3) a(0) = 2 (mod 2)")

    # ------------------------------------------------------------------ 3
    LOG.section("3. Theorem 3, Lemma 3' and Conjecture 2 (zigzag numbers)")
    NG = 40 if not args.quick else 24
    Ai = eulerian_A(GI, NG)
    Am = eulerian_A(GMI, NG)

    def pow2den(u):
        return all((x.denominator & (x.denominator - 1)) == 0 for x in u)

    LOG.check(all(pow2den(u) for u in Ai + Am),
              "A_n(i), A_n(-i) lie in Z[i][1/2] for n <= %d" % NG)
    # Stirling-number formula of step 1
    S = [[0] * (NG + 2) for _ in range(NG + 2)]
    S[0][0] = 1
    for n in range(1, NG + 1):
        for r in range(1, n + 1):
            S[n][r] = r * S[n - 1][r] + S[n - 1][r - 1]
    ok = True
    for c, A in ((GI, Ai), (GMI, Am)):
        inv = gscale(Fraction(1, 2), gadd(G1, c))
        for n in range(NG + 1):
            tot = G0
            for r in range(n + 1):
                tot = gadd(tot, gscale(factorial(r) * S[n][r],
                                       gmul(gpow(c, r), gpow(inv, r + 1))))
            if tot != A[n]:
                ok = False
    LOG.check(ok, "A_n(c) = sum_r r! S(n,r) c^r ((1+c)/2)^(r+1), n <= %d" % NG)
    ok = True
    for n in range(1, NG + 1):
        if gscale(2, gmul(gpow(GI, n + 1), Am[n])) != (Fraction(E[n]), Fraction(0)):
            ok = False
        if Ai[n] != gscale((-1) ** (n + 1), Am[n]):
            ok = False
    ok0 = gadd(GMI, gscale(2, gmul(GI, Am[0]))) == G1
    LOG.check(ok and ok0, "E(n) = 2 i^(n+1) A_n(-i) and A_n(i) = (-1)^(n+1) A_n(-i), 1 <= n <= %d; "
                          "constant term -i + 2i A_0(-i) = 1" % NG)
    # distribution relation and the exact form of A*_n
    ok, cnt = True, 0
    NDIST = 16 if not args.quick else 10
    for (c, A, Aother) in ((GI, Ai, Am), (GMI, Am, Ai)):
        for M in (3, 5, 7, 9, 15, 25, 27):
            cM = gpow(c, M % 4)
            AM = A if cM == c else Aother
            cj = [gpow(c, j % 4) for j in range(M)]
            for n in range(NDIST + 1):
                tot = G0
                for k in range(n + 1):
                    inner = G0
                    for j in range(M):
                        inner = gadd(inner, gscale(j ** (n - k), cj[j]))  # 0^0 = 1
                    tot = gadd(tot, gscale(comb(n, k) * M ** k, gmul(AM[k], inner)))
                cnt += 1
                if tot != A[n]:
                    ok = False
    LOG.check(ok, "distribution relation: A_n(c) = sum_k binom(n,k) M^k A_k(c^M) sum_{j<M} c^j j^(n-k) "
                  "(M in 3,5,7,9,15,25,27; n <= %d; %d cases)" % (NDIST, cnt))
    ok, cnt = True, 0
    for (c, A, Aother) in ((GI, Ai, Am), (GMI, Am, Ai)):
        for (p, e) in ((3, 1), (3, 2), (3, 3), (5, 1), (5, 2), (7, 1), (11, 1), (13, 1)):
            M = p ** e
            cM = gpow(c, M % 4)
            AM = A if cM == c else Aother
            cp = gpow(c, p % 4)
            Ap = A if cp == c else Aother
            cj = [gpow(c, j % 4) for j in range(M)]
            for n in range(NDIST + 1):
                astar = gadd(A[n], gscale(-p ** n, Ap[n]))
                tot = G0
                for k in range(n + 1):
                    inner = G0
                    for j in range(M):
                        if j % p:
                            inner = gadd(inner, gscale(j ** (n - k), cj[j]))
                    tot = gadd(tot, gscale(comb(n, k) * M ** k, gmul(AM[k], inner)))
                cnt += 1
                if tot != astar:
                    ok = False
    LOG.check(ok, "A*_n = A_n(c) - p^n A_n(c^p) = sum_k binom(n,k) M^k A_k(c^M) S_(n-k) exactly "
                  "(8 prime powers M <= 27, n <= %d; %d cases)" % (NDIST, cnt))

    # odd prime powers
    primes = primes_upto(PP)
    ppowers = []
    for p in primes:
        if p == 2:
            continue
        q, e = p, 1
        while q <= PP:
            ppowers.append((q, p, e))
            q *= p
            e += 1
    ppowers.sort()

    # explicit formula (Steps 3 and 5 of the proof of Theorem 3) in integer form:
    #   (1 - eps_n p^n) E(n) == i^(n+1) (1 + c^M) sum_{j<M, p!|j} (-i)^j j^n   (mod p^e Z[i]),
    # and for n = 0:  c - c^p == (1 + c^M) sum_{j<M, p!|j} c^j   (mod p^e Z[i]),  c = -i.
    ok, cnt = True, 0
    IPOW = [(1, 0), (0, 1), (-1, 0), (0, -1)]       # i^k
    MIPOW = [(1, 0), (0, -1), (-1, 0), (0, 1)]      # (-i)^k
    for (q, p, e) in ppowers:
        if q > PPSUM:
            break
        cM = MIPOW[q % 4]
        onepc = (1 + cM[0], cM[1])
        chi = 1 if p % 4 == 1 else -1
        for n in range(0, NSUM + 1):
            sr = si = 0
            for j in range(1, q):
                if j % p == 0:
                    continue
                w = pow(j, n, q)
                u = MIPOW[j % 4]
                sr += u[0] * w
                si += u[1] * w
            # multiply by (1 + c^M)
            tr = onepc[0] * sr - onepc[1] * si
            ti = onepc[0] * si + onepc[1] * sr
            if n == 0:
                cp = MIPOW[p % 4]
                lr, li = 0 - cp[0], -1 - cp[1]      # c - c^p with c = -i
            else:
                u = IPOW[(n + 1) % 4]
                tr, ti = u[0] * tr - u[1] * ti, u[0] * ti + u[1] * tr
                eps = 1 if (chi == 1 or n % 2 == 1) else -1
                lr, li = (1 - eps * pow(p, n, q)) * E[n], 0
            cnt += 1
            if (tr - lr) % q or (ti - li) % q:
                ok = False
    LOG.check(ok, "explicit formula for (1 - eps p^n) E(n) mod p^e Z[i], odd prime powers <= %d, "
                  "0 <= n <= %d (%d cases)" % (PPSUM, NSUM, cnt))

    # Theorem 3
    t = time.time()
    ok, ok_zero, ok_n0, cnt, cnt0, cnt_m = True, True, True, 0, 0, 0
    for (q, p, e) in ppowers:
        phi = q - q // p
        Em = [x % q for x in E]
        chi = 1 if p % 4 == 1 else -1
        F = [0] * (NE + 1)   # F[n] = (1 - eps_n p^n) E(n) mod q
        pw = 1
        for n in range(NE + 1):
            eps = 1 if (chi == 1 or n % 2 == 1) else -1
            F[n] = (1 - eps * pw) * Em[n] % q
            pw = pw * p % q
        for n in range(0, NE - phi + 1):
            cnt += 1
            if (F[n + phi] - chi * F[n]) % q:
                ok = False
            if n >= 1 and (Em[n] == 0) != (Em[n + phi] == 0):
                ok_zero = False
        for m in (2, 3, 5):
            sgn = chi if m % 2 else 1
            for n in range(0, min(NE - m * phi, 200) + 1):
                cnt_m += 1
                if (F[n + m * phi] - sgn * F[n]) % q:
                    ok = False
        if chi == 1:
            for n in range(phi, NE + 1, phi):
                cnt0 += 1
                if Em[n]:
                    ok_n0 = False
    LOG.check(ok, "Theorem 3: (1 - eps p^n')E(n') == chi^m (1 - eps p^n)E(n) (mod p^e), eps = chi^(n+1), "
                  "chi = (-1)^((p-1)/2): all %d odd prime powers <= %d, m = 1 and every n >= 0 "
                  "with n' <= %d (%d congruences), plus m = 2,3,5 for n <= 200 (%d)"
              % (len(ppowers), PP, NE, cnt, cnt_m))
    LOG.check(ok_zero, "p^e | E(n) <=> p^e | E(n + phi(p^e)) for all those (p^e, n), n >= 1")
    LOG.check(ok_n0, "p == 1 (mod 4): p^e | E(m phi(p^e)) for m >= 1 (%d instances); "
                     "so the converse of Conjecture 2 fails at k = 0" % cnt0)
    LOG.info("(Theorem 3 block took %.1f s)" % (time.time() - t))

    # Lemma 3'
    ok_even = all(E[n] & 1 for n in range(0, NE + 1, 2))
    ok_odd = all(v2(E[k]) == k - v2(k + 1) for k in range(1, NE + 1, 2))
    LOG.check(ok_even and ok_odd,
              "Lemma 3': E(2j) odd and v2(E(k)) = k - v2(k+1) for odd k, all indices <= %d" % NE)

    # Conjecture 2, directly
    t = time.time()
    ok, cnt, zeros = True, 0, 0
    for d in range(3, D2 + 1):
        phi = euler_phi(d)
        Em = [E[n] % d for n in range(K2 + 1)]
        for r in range(phi):
            seen = False
            for k in range(r, K2 + 1, phi):
                if seen:
                    cnt += 1
                    if Em[k]:
                        ok = False
                elif Em[k] == 0:
                    seen = True
                    zeros += 1
    LOG.check(ok, "Conjecture 2: d | E(k) => d | E(k + m phi(d)), all 3 <= d <= %d, all k >= 0, "
                  "indices <= %d (%d first zeros, %d later terms checked)" % (D2, K2, zeros, cnt))
    ok, cnt = True, 0
    for d in range(3, D2 + 1, 2):
        phi = euler_phi(d)
        Em = [E[n] % d for n in range(K2 + 1)]
        for r in range(phi):
            pattern = set(Em[k] == 0 for k in range(r if r >= 1 else phi, K2 + 1, phi))
            cnt += 1
            if len(pattern) > 1:
                ok = False
    LOG.check(ok, "for odd d the converse holds for k >= 1: d | E(k) <=> d | E(k + m phi(d)) "
                  "(odd 3 <= d <= %d, indices 1..%d, %d residue classes)" % (D2, K2, cnt))
    ok, cnt, zeros = True, 0, 0
    allpp = [q for (q, p, e) in ppowers] + [2 ** f for f in range(2, 20) if 2 ** f <= PP]
    for d in sorted(allpp):
        phi = euler_phi(d)
        Em = [x % d for x in E]
        for r in range(phi):
            seen = False
            for k in range(r, NE + 1, phi):
                if seen:
                    cnt += 1
                    if Em[k]:
                        ok = False
                elif Em[k] == 0:
                    seen = True
                    zeros += 1
    LOG.check(ok, "Conjecture 2 for all %d prime powers 2 < p^e <= %d (p = 2 included), indices <= %d "
                  "(%d first zeros, %d later terms checked)" % (len(allpp), PP, NE, zeros, cnt))
    ok, cnt = True, 0
    for k in range(0, 12):
        d = E[k]
        if k == 3:
            continue
        phi = euler_phi(d)
        for j in range(k + phi, NE + 1, phi):
            cnt += 1
            if E[j] % d:
                ok = False
    LOG.check(ok, "'In particular': E(k) | E(k + m phi(E(k))) for k = 0..11, k != 3, indices <= %d "
                  "(%d instances; nontrivial ones exist for k = 4..9)" % (NE, cnt))
    LOG.check(E[3] == 2 and E[4] % 2 == 1, "the exception k = 3: E(3) = 2, phi(2) = 1, E(4) = 5 is odd")
    LOG.check(E[3] % 4 != 0 and E[5] % 4 == 0 and E[0] % 5 != 0 and E[4] % 5 == 0,
              "converse fails: 4 | E(5) but not E(3) (phi(4) = 2); 5 | E(4) but not E(0) (phi(5) = 4)")
    LOG.info("(Conjecture 2 block took %.1f s)" % (time.time() - t))

    # ------------------------------------------------------------------ 4
    LOG.section("4. Theorem A: 2-adic valuation of A386381 (A402435; divisibility by A060818)")
    # recurrence (S)
    ok = True
    for n in range(NS):
        tot = (n * n + 2 * n + 2) * a[n + 1]
        for k in range(1, n + 1, 2):
            tot += comb(n, k) ** 2 * A373433[k] * (
                (2 * n - 2 * k + 3) * a[n - k + 2] - (n - k) ** 2 * a[n - k])
        if tot != a[n + 3]:
            ok = False
            break
    LOG.check(ok, "recurrence (S) for 0 <= n < %d" % NS)

    def Omega(n, i):
        if i == 0:
            return Fraction(2 * (n + 1) * (n * n + 1))
        nu = n - 2 * i
        return comb(n, 2 * i) ** 2 * factorial(2 * i) * (
            Fraction(nu * nu * (2 * nu + 1) * E[2 * i + 1], 2 * i + 1) - 2 * i * E[2 * i - 1])

    ok, ok_int = True, True
    for n in range(NS):
        tot = 0
        for i in range(n // 2 + 1):
            om = Omega(n, i)
            if om.denominator != 1:
                ok_int = False
            tot += om * a[n + 1 - 2 * i]
        if tot != a[n + 3]:
            ok = False
    LOG.check(ok and ok_int, "collected form a(n+3) = sum_i Omega(n,i) a(n+1-2i), Omega(n,i) integers, "
                             "0 <= n < %d" % NS)

    def omega(N, i):
        return Omega(2 * N - 1, i) / 4 ** (i + 1)

    NW = NS // 2
    ok_int, ok_bound, ok_16, ok_expl, minslack = True, True, True, True, None
    for N in range(1, NW + 1):
        for i in range(0, N):
            w = omega(N, i)
            if w.denominator != 1:
                ok_int = False
            if i >= 2 and w != 0:
                bound = 2 * i - 2 - s2(i) - max(1, v2(i + 1))
                slack = v2q(w) - bound
                if slack < 0:
                    ok_bound = False
                minslack = slack if minslack is None else min(minslack, slack)
            if i >= 4 and w.numerator % 16:
                ok_16 = False
        e0 = 2 * N * (2 * N * N - 2 * N + 1)
        e1 = Fraction((2 * N - 1) ** 2 * (N - 1) ** 2 * (N - 2) * (4 * N * N - 9 * N + 6), 3)
        nu = 2 * N - 5
        e2 = Fraction(3 * comb(2 * N - 1, 4) ** 2 * (2 * nu * nu * (2 * nu + 1) - 5), 5)
        nu = 2 * N - 7
        e3 = Fraction(45 * comb(2 * N - 1, 6) ** 2 * (17 * nu * nu * (2 * nu + 1) - 42), 7)
        if [omega(N, i) for i in range(4)] != [e0, e1, e2, e3]:
            ok_expl = False
    LOG.check(ok_expl, "explicit formulas for omega_0..omega_3 (N <= %d)" % NW)
    LOG.check(ok_int, "omega_i(N) is an integer for all 0 <= i < N <= %d" % NW)
    LOG.check(ok_bound, "v2(omega_i) >= 2i - 2 - s(i) - max(1, v2(i+1)) for i >= 2 (N <= %d; "
                        "minimal slack %s)" % (NW, minslack))
    LOG.check(ok_16, "omega_i(N) == 0 (mod 16) for all i >= 4 (N <= %d)" % NW)
    ok = all(2 * i - 2 - s2(i) - max(1, v2(i + 1)) >= 4 for i in range(4, 5000)) and \
        [2 * i - 2 - s2(i) - max(1, v2(i + 1)) for i in (2, 3, 4, 5, 6, 7)] == [0, 0, 4, 5, 7, 6]
    LOG.check(ok, "the bound equals 0,0,4,5,7,6 for i = 2..7 and is >= 4 for 4 <= i < 5000")
    ok = all(v2(E[2 * i + 1]) == 2 * i - v2(i + 1) and v2(2 * i * E[2 * i - 1]) == 2 * i - 1
             and v2(factorial(2 * i)) == 2 * i - s2(i) for i in range(1, 400))
    LOG.check(ok, "v2(E(2i+1)) = 2i - v2(i+1), v2(2i E(2i-1)) = 2i - 1, v2((2i)!) = 2i - s(i), i < 400")
    ok = all((comb(n + 32, r) - comb(n, r)) % 8 == 0 for n in range(0, 1200) for r in range(8)) \
        and all(comb(32, l) % 8 == 0 for l in range(1, 8))
    LOG.check(ok, "binom(n+32,r) == binom(n,r) (mod 8) for r <= 7, n < 1200; 8 | binom(32,l), 1 <= l <= 7")
    ok = all(int(omega(N + 16, i)) % 16 == int(omega(N, i)) % 16
             for N in range(1, 4 * 16 + 1) for i in range(4))
    LOG.check(ok, "omega_i(N+16) == omega_i(N) (mod 16) for i <= 3, 1 <= N <= 64")

    beta = {1: 1, 2: 2, 3: 8, 4: 7, 5: 9, 6: 10, 7: 12, 8: 7, 9: 9, 10: 2, 11: 8, 12: 7,
            13: 9, 14: 10, 15: 12, 0: 15}
    print()
    print("       the 16-row table (omega_i from N = r + 16; all values mod 16)")
    print("       N mod 16 | w0 w1 w2 w3 | b(N) b(N-1) b(N-2) b(N-3) | sum | b(N+1)")
    ok = True
    for r in range(16):
        N = r + 16
        w = [int(omega(N, i)) % 16 for i in range(4)]
        b = [beta[(r - i) % 16] for i in range(4)]
        tot = sum(x * y for x, y in zip(w, b)) % 16
        print("       %8d | %2d %2d %2d %2d | %4d %6d %6d %6d | %3d | %4d"
              % (r, w[0], w[1], w[2], w[3], b[0], b[1], b[2], b[3], tot, beta[(r + 1) % 16]))
        if tot != beta[(r + 1) % 16]:
            ok = False
    print()
    LOG.check(ok, "16-row table closes: beta(N+1) == sum_{i<=3} omega_i(N) beta(N-i) (mod 16) for every N mod 16")

    B = [None]
    ok_int = True
    for N in range(1, NA // 2 + 1):
        x = Fraction(a[2 * N], 4 ** (N - 1))
        if x.denominator != 1:
            ok_int = False
        B.append(x.numerator)
    LOG.check(B[1:5] == [1, 2, 40, 4135] and [x % 16 for x in B[1:5]] == [1, 2, 8, 7],
              "base cases B_1..B_4 = 1, 2, 40, 4135 == 1, 2, 8, 7 (mod 16)")
    LOG.check(ok_int and all(B[N] % 16 == beta[N % 16] for N in range(1, NA // 2 + 1)),
              "B_N = a(2N)/4^(N-1) is an integer and == beta(N mod 16) (mod 16), 1 <= N <= %d" % (NA // 2))
    ok = True
    for N in range(4, NW + 1):
        full = sum(int(omega(N, i)) * B[N - i] for i in range(N))
        if full != B[N + 1]:
            ok = False
        if N >= 4 and (B[N + 1] - sum(int(omega(N, i)) * B[N - i] for i in range(4))) % 16:
            ok = False
    LOG.check(ok, "B_(N+1) = sum_i omega_i(N) B_(N-i), and the 4-term truncation mod 16, 4 <= N <= %d" % NW)

    # an observation that is NOT proved in the note
    obs = []
    for k in range(2, 10):
        P = 1 << k
        top = NA // 2 - P
        if top >= 1:
            obs.append("k=%d: %s (N <= %d)" % (k, all((B[N + P] - B[N]) % P == 0 for N in range(1, top + 1)), top))
    LOG.info("observation (not proved): B_(N+2^k) == B_N (mod 2^k): " + "; ".join(obs))

    # identity (O) and its termwise valuations
    ok, ok_val, ok_dig, cnt = True, True, True, 0
    for N in range(0, NO + 1):
        tot = 0
        target = 2 * N - s2(N)
        for m in range(1, N + 2):
            j = N + 1 - m
            sign = -1 if j & 1 else 1
            first = a[2 * m] * comb(2 * N, 2 * m - 2) ** 2 * factorial(2 * N - 2 * m + 2)
            second = 0
            if m <= N:
                second = a[2 * m] * comb(2 * N, 2 * m - 1) ** 2 * factorial(2 * N - 2 * m + 1)
            tot += sign * (first + second)
            cnt += 1
            if m == 1:
                if first != factorial(2 * N) or v2(first) != target:
                    ok_val = False
            else:
                if v2(first) < target + 1:
                    ok_val = False
                if v2(comb(2 * N, 2 * j)) != v2(comb(N, j)):
                    ok_dig = False
            if m <= N:
                if v2(second) < target + 1:
                    ok_val = False
                if v2(comb(2 * N, 2 * j - 1)) != s2(j - 1) + s2(N - j) + 2 - s2(N):
                    ok_dig = False
                if v2(factorial(2 * j - 1)) != 2 * j - 2 - s2(j - 1):
                    ok_dig = False
                if not (s2(j - 1) + s2(N - j) >= s2(N - 1) >= s2(N) - 1):
                    ok_dig = False
        if tot != a[2 * N + 1]:
            ok = False
    LOG.check(ok, "identity (O) for 0 <= N <= %d" % NO)
    LOG.check(ok_val, "in (O): the first term for j = N is (2N)!, every other term has v2 >= 2N - s(N) + 1 "
                      "(N <= %d, %d pairs (N,j))" % (NO, cnt))
    LOG.check(ok_dig, "the digit-sum identities and inequalities used in Step 3 (N <= %d)" % NO)

    def rho(N):
        if N % 4 in (0, 1):
            return 0
        if N % 4 == 2:
            return 1
        return 3 if N % 8 == 3 else 2

    ok_odd = all(v2(a[2 * N + 1]) == 2 * N - s2(N) == v2(factorial(2 * N))
                 for N in range(0, (NA - 1) // 2 + 1))
    ok_even = all(v2(a[2 * N]) == 2 * N - 2 + rho(N) for N in range(1, NA // 2 + 1))
    LOG.check(ok_odd, "Theorem A: v2(a(2N+1)) = v2((2N)!) = 2N - s(N), all 2N+1 <= %d" % NA)
    LOG.check(ok_even, "Theorem A: v2(a(2N)) = 2N - 2 + rho(N), all 2 <= 2N <= %d" % NA)
    ok = all(a402435(n) == n + 1 - v2(a[n]) for n in range(0, NA + 1))
    LOG.check(ok, "A402435(n) = n + 1 - v2(A386381(n)) for all 0 <= n <= %d" % NA)
    ok = all(a402435(n) == (1 + s2(n) if n % 2 else 3 - rho(n // 2)) for n in range(1, 100000))
    LOG.check(ok, "the program of A402435 equals 1 + s(n) (n odd), 3 - rho(n/2) (n even), 1 <= n < 10^5")
    ok = all((2 * a[n]) % (1 << (n - s2(n))) == 0 for n in range(0, NA + 1))
    LOG.check(ok, "A060818(n) divides 2*A386381(n) for all 0 <= n <= %d" % NA)
    exact = [n for n in range(0, NA + 1) if v2(2 * a[n]) == n - s2(n)]
    LOG.check(exact == [n for n in range(2, NA + 1) if n == 2 or (n >= 8 and n & (n - 1) == 0)],
              "v2(2 a(n)) = n - s(n) exactly when n = 2 or n = 2^k with k >= 3 (n <= %d): %s" % (NA, exact))

    # optional symbolic check of the operator identity
    try:
        import sympy as sp
    except Exception:
        sp = None
    if sp is None:
        LOG.info("sympy not available: symbolic check of the operator identity skipped")
    else:
        x = sp.symbols("x")
        U = sp.Function("U")(x)
        y = (1 + sp.sin(x)) / sp.cos(x)
        Dth = lambda f: sp.diff(x * sp.diff(f, x), x)
        th = lambda f: x * sp.diff(f, x)
        W = y * U                       # stands for D theta U
        lhs = Dth(W)
        rhs = x * W + 2 * (th(U) + U) + sp.tan(x) * (2 * th(W) + 3 * W - x * U)
        expr = lhs - rhs
        # impose D theta U = y U, i.e. U'' = (y U - U')/x
        expr = expr.subs(sp.Derivative(U, (x, 2)), (y * U - sp.diff(U, x)) / x)
        expr = sp.simplify(sp.expand_trig(sp.simplify(expr)))
        LOG.check(expr == 0, "operator identity (D theta)^2 U = x D theta U + 2(theta+1)U + "
                             "tan x [(2 theta+3) D theta U - x U] modulo D theta U = y U (sympy %s)"
                  % sp.__version__)

    print()
    print("=" * 78)
    if LOG.failed:
        print("RESULT: %d CHECK(S) FAILED" % LOG.failed)
    else:
        print("RESULT: all checks passed")
    print("total time %.1f s" % (time.time() - LOG.t0))
    return 1 if LOG.failed else 0


if __name__ == "__main__":
    sys.exit(main())
