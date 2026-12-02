# Conjecture 3.7 of arXiv:2612.00554 is false

Status: not peer reviewed, prepared with assistance from Claude (Anthropic). The counterexamples were found by one pass and confirmed by a second pass with its own programs (below). Everything is exact integer or rational arithmetic.

**Source.** M. D. Booth and A. Vraciu, *A family of matrices detecting the weak Lefschetz property for monomial almost complete intersections in three variables*, [arXiv:2612.00554v1](https://arxiv.org/abs/2612.00554) [math.AC], 30 Nov 2026.

## The conjecture

For integers $`K, a_3 \ge 1`$ with

```math
K + a_3 \le L \le 2K \qquad\qquad (12)
```

and $`\varepsilon \in \{0,1\}`$, the paper defines a $`2L \times 2L`$ matrix $`A^{(\varepsilon)}(t)`$ over $`\mathbb{Q}[t]`$ by its eqs. (10)–(11). Here $`\binom{\alpha}{\beta}`$ means the polynomial $`\alpha(\alpha-1)\cdots(\alpha-\beta+1)/\beta!`$, which is $`0`$ when $`\beta < 0`$.

- **Left columns**, $`1 \le j \le 2L - a_3`$: the entry is $`\binom{t}{i-j+K}`$ for $`i \le L`$ and $`\binom{t}{j-i+L-K}`$ for $`i > L`$.
- **Right columns**, $`j = 2L - a_3 + 1 + \ell`$ with $`0 \le \ell \le a_3 - 1`$: the entry is $`(-1)^{L-K+i-\ell}\binom{t+L-i+\ell}{a_3-1}`$ for $`i \le L`$ and $`(-1)^{i-K-\ell+\varepsilon}\binom{2L-i+\ell}{a_3-1}`$ for $`i > L`$.

Under the paper's standing assumptions, and for the values of $`t`$ of parity $`\varepsilon`$ that it considers, $`\det A^{(\varepsilon)}(t) = 0`$ exactly when the algebra $`F[x,y,z]/(x^{a_1+t}, y^{a_2+t}, z^{a_3+t}, x^{a_1}y^{a_2}z^{a_3})`$ fails the weak Lefschetz property (proof of its Corollary 3.8). Here $`a_1 = 2L - K - a_3`$ and $`a_2 = L + K`$.

> **Conjecture 3.7.** Let $`(K, L, a_3)`$ be a triple of integers satisfying the conditions in (12), and set $`\delta = L - K`$. Then the degree of $`\det A^{(\varepsilon)}(t)`$ is $`L^2 - a_3\delta + \max\{0, \delta - K + 2a_3 - 3\}`$.

The paper proves the case $`a_3 = 1`$ (Corollary 4.5). It also remarks that experiments suggest the formula stays correct when the condition $`L \le 2K`$ is dropped.

## Counterexamples

| $`(K, L, a_3)`$ | $`(a_1, a_2, a_3)`$ | true degree ($`\varepsilon = 0`$ and $`1`$) | Conjecture 3.7 |
|---|---|---|---|
| $`(5, 10, 5)`$ | $`(10, 15, 5)`$ | 83 | 82 |
| $`(8, 15, 6)`$ | $`(16, 23, 6)`$ | 193 | 191 |

$`(5,10,5)`$ is the smallest counterexample: every triple with $`L \le 9`$ satisfies the conjecture, and $`(5,10,5)`$ is the only failure with $`L = 10`$. It lies on the boundary of (12), since $`K + a_3 = L = 2K`$. $`(8,15,6)`$ lies strictly inside (12). For $`(5,10,5)`$ the leading coefficient of $`\det A^{(\varepsilon)}(t)`$ is $`\mp 1/117589433664657740771904625861690069221511224360960000000000000`$ for $`\varepsilon = 0, 1`$; this was computed symbolically by the first pass.

`scan_output.txt` lists every triple satisfying (12) with $`L \le 19`$ (330 triples). The conjecture fails for 35 of them, and for both values of $`\varepsilon`$ in each case.

## How the degrees were computed

`wlp_check.py` builds $`A^{(\varepsilon)}(t)`$ exactly as in eqs. (10)–(11).

1. **A priori bound.** Each entry in row $`i`$ has degree at most $`i - 1 + K`$ (if $`i \le L`$) or $`\max(3L - a_3 - i - K, 0)`$ (if $`i > L`$). The sum $`D`$ of these bounds the degree of the determinant.
2. **Exact degree.** The script evaluates $`\det A^{(\varepsilon)}(t)`$ at $`t = 0, 1, \dots, D+1`$ as exact integer determinants (python-flint). The degree is the largest $`k`$ for which the $`k`$-th finite differences are not all zero.
3. **Consistency with the paper.**
   - Example 2.5, $`(K, L, a_3) = (4, 7, 2)`$: degree 43, as stated.
   - Theorem 3.1, the closed form for $`\det A^{(\varepsilon)}(-K)`$: reproduced exactly for both counterexamples and both $`\varepsilon`$. The values are $`-1`$ and $`+1`$ for $`(5,10,5)`$, and $`-8`$ for $`(8,15,6)`$.

`system6_check.py` takes a second route that does not use eqs. (10)–(11). It builds the paper's linear system (6),

```math
C\,(x+y)^t \equiv \sum_{\ell<a_3} d_\ell\, x^{k-\ell}y^{\ell}\, Q \pmod{(x^{t+a_1}, y^{t+a_2}, x^{a_1}y^{a_2})},
```

directly from polynomials, with $`Q`$ from Lemma 2.2. Its determinant equals $`\pm\det A^{(\varepsilon)}(t)`$ at every tested $`t \ge L`$ with $`t \equiv \varepsilon \pmod 2`$: 107 values of $`t`$ for $`(5,10,5)`$ and 216 for $`(8,15,6)`$. These samples alone give the degrees 83 and 193, and 43 for Example 2.5.

Run `python3 wlp_check.py`, `python3 system6_check.py` and `python3 scan.py 19`. The outputs are in `wlp_check_output.txt`, `system6_check_output.txt` and `scan_output.txt`.

## Further observations (from data, not proved)

- **A corrected formula.** Put $`u = \delta - K + 2a_3 - 3`$. The formula

  ```math
  \deg\det A^{(\varepsilon)}(t) = L^2 - a_3\delta + \sum_{j\ge0}\max(0,\ u - 6j)
  ```

  fits all 330 triples with $`L \le 19`$. Conjecture 3.7 keeps only the $`j = 0`$ term, so it is correct exactly when $`u \le 6`$.
- **The remark about dropping $`L \le 2K`$ also fails.** For $`(K, L, a_3) = (1, 3, 1)`$ and $`(2, 5, 1)`$ the determinant is identically zero.

## Effect on the paper

None of the paper's proved results is affected:

- Corollary 3.8 needs only that the determinant is not identically zero, which is Theorem 3.1.
- Corollary 4.5 has $`a_3 = 1`$, where $`u < 0`$.

Only the remark that Conjecture 3.7 "would supply a rough upper bound" on the number of exceptional $`t`$ needs the corrected degree.

## Prior work

The paper has only version 1. A search on 2 Dec 2026 found nothing: GitHub issues, pull requests and code for "2612.00554", and a web search on the arXiv number, the authors and "Conjecture 3.7". We found no earlier report that the conjecture is false.
