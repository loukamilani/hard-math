# Three OEIS conjectures of Peter Bala: A195055, A227463 and A334856

Status: not peer reviewed, prepared with assistance from Claude (Anthropic). The proofs were written by one pass. A second pass refereed them line by line and checked them with its own programs (listed below).

| Entry | Conjecture (Peter Bala) | Section |
|---|---|---|
| [A195055](https://oeis.org/A195055) | the constants $`c(k)`$ in a series for $`\pi^2/3`$ are $`4\sum_{i=0}^{k}(2i+1)^{-2}`$ (Nov 26 2026) | 1 |
| [A227463](https://oeis.org/A227463) | 2-adic valuations of $`a(8n+1), a(8n+3), a(8n+5), a(8n+4)`$ (Sep 03 2026) | 2 |
| [A334856](https://oeis.org/A334856) | 2-adic valuations of $`a(8n+4), a(8n+2), a(8n+6)`$ (Sep 06 2026) | 3 |

Files in this folder:

- `a195055_check.py` and its output. It sums $`\sum_n S(n)/P(n)`$ exactly by partial fractions, in terms of $`\zeta(2)`$, $`\zeta(3)`$ and harmonic numbers, for $`k = 0, \dots, 10`$. It also sums it numerically and checks the four finite-sum lemmas below in exact rationals for $`n \le 150`$.
- `a195055_pf.py` and its output. It checks the partial-fraction coefficients of Step 2 symbolically for $`m = 1, 3, \dots, 11`$, and identity (1) of Step 1 numerically for $`m = 1, \dots, 8`$.
- `twoadic_check.py` and its output. It computes A227463 and A334856 for indices up to 520 from a recurrence for $`e^{t f(x)}`$ that is independent of the proofs. It checks the DATA sections and every conjectured valuation; there are no failures.

---

## 1. A195055

### 1.1 Statement

The FORMULA section of A195055 (revision #87) contains:

> More generally, for k >= 0, Pi^2/3 = c(k) - (2\*k + 1)\*(2\*k + 1)!\*Sum_{n >= 1} ( Sum_{i = 0..2\*k+1} 1/(n + i)^2 )/( Product_{i = 0..2\*k+1} (n + i) ), where {c(k)}k>=0 is a sequence rational numbers beginning [4, 40/9, 1036/225, 51664/11025, 469876/99225, 57251896/12006225, ...]. We conjecture that c(k) = 4\*Sum_{i = 0..k} 1/(2\*i + 1)^2. - _Peter Bala_, Nov 26 2026

Write $`m = 2k+1`$, $`P(n) = n(n+1)\cdots(n+m)`$, $`S(n) = \sum_{i=0}^{m}(n+i)^{-2}`$, $`H_n = \sum_{i\le n} 1/i`$ and $`H^{(2)}_n = \sum_{i\le n} 1/i^2`$, with $`H_0 = H^{(2)}_0 = 0`$.

**Theorem 1.** For every $`k \ge 0`$,

```math
m\cdot m!\sum_{n\ge1}\frac{S(n)}{P(n)} = 4\sum_{i=0}^{k}\frac{1}{(2i+1)^2} - \frac{\pi^2}{3}.
```

So the conjecture is true.

### 1.2 Proof

**Step 1 (summation by parts; any $`m \ge 1`$).** Let $`g(n) = 1/(n(n+1)\cdots(n+m-1))`$. Then $`g(n) - g(n+1) = m/P(n)`$. For $`n \ge 2`$, $`S(n) - S(n-1) = (n+m)^{-2} - (n-1)^{-2}`$. Also $`S(1) = H^{(2)}_{m+1}`$, $`g(1) = 1/m!`$, and $`S(N)g(N+1) \to 0`$. Abel summation gives

```math
m\sum_{n\ge1}\frac{S(n)}{P(n)} = \frac{H^{(2)}_{m+1}}{m!} + \sum_{n\ge2} g(n)\Bigl[\frac{1}{(n+m)^2} - \frac{1}{(n-1)^2}\Bigr].
```

Shifting the index, $`\sum_{n\ge2} g(n)/(n-1)^2 = \sum_{n\ge1} 1/(n^2(n+1)\cdots(n+m))`$. In the other sum, restore the term $`n = 1`$, which is $`1/(m!(m+1)^2)`$. The two summands differ by $`-m f(n)`$, where $`f(n) = 1/(n^2(n+1)\cdots(n+m-1)(n+m)^2)`$. Since $`H^{(2)}_{m+1} - (m+1)^{-2} = H^{(2)}_m`$,

```math
m\cdot m!\sum_{n\ge1}\frac{S(n)}{P(n)} = H^{(2)}_m - m\cdot m!\sum_{n\ge1} f(n). \qquad\text{(1)}
```

**Step 2 (partial fractions, $`m`$ odd).** Computing residues gives

```math
f(n) = \frac{\alpha}{n^2} + \frac{\alpha}{(n+m)^2} + \sum_{j=0}^{m}\frac{\beta_j}{n+j},
```

with:

- $`\alpha = 1/((m-1)!\,m^2)`$; the two double poles have equal coefficients because $`(-1)^{m-1} = 1`$;
- $`\beta_j = (-1)^{j-1}\binom{m}{j}/(m!\,j\,(m-j))`$ for $`1 \le j \le m-1`$;
- $`\beta_m = \alpha(H_m + 1/m)`$.

Since $`f(n) = O(n^{-m-3})`$, $`\sum_j\beta_j = 0`$, and hence $`\sum_{n\ge1}\sum_j \beta_j/(n+j) = -\sum_j\beta_j H_j`$. Using $`m\cdot m!\,\alpha = 1`$, $`m\cdot m!\,\beta_j = (-1)^{j-1}\binom{m}{j}(1/j + 1/(m-j))`$ and $`m\cdot m!\,\beta_m H_m = H_m^2 + H_m/m`$,

```math
m\cdot m!\sum_{n\ge1} f(n) = 2\zeta(2) - H^{(2)}_m - H_m^2 - \frac{H_m}{m}
- \sum_{j=1}^{m-1}(-1)^{j-1}\binom{m}{j}\frac{H_j}{j} - \sum_{j=1}^{m-1}(-1)^{j-1}\binom{m}{j}\frac{H_j}{m-j}. \qquad\text{(2)}
```

**Step 3 (finite sums).** For $`n \ge 1`$:

- (a) $`\sum_{j=1}^{n}(-1)^{j-1}\binom{n}{j}\frac1j = H_n`$;
- (b) $`\sum_{j=1}^{n}(-1)^{j-1}\binom{n}{j}H_j = \frac1n`$;
- (c) $`\sum_{j=1}^{n-1}(-1)^{j-1}\binom{n}{j} = 1 + (-1)^n`$.

(a) follows by induction from $`\binom{n}{j} - \binom{n-1}{j} = \binom{n-1}{j-1}`$ and $`\binom{n-1}{j-1}/j = \binom{n}{j}/n`$. For (b), swap the sums and use $`\sum_{j\ge l}(-1)^{j-1}\binom{n}{j} = (-1)^{l-1}\binom{n-1}{l-1}`$. (c) is the binomial theorem.

*Lemma A.* $`\sum_{j=1}^{n}(-1)^{j-1}\binom{n}{j}H_j/j = H^{(2)}_n`$. Splitting $`\binom{n}{j} = \binom{n-1}{j} + \binom{n-1}{j-1}`$, the increment in $`n`$ is $`\frac1n\cdot`$(b) $`= 1/n^2`$.

*Lemma B.* $`V(n) := \sum_{i=1}^{n}(-1)^{i-1}\binom{n}{i}H_{n-i}/i = H_n^2 - H^{(2)}_n + H^{(2)}_{\lfloor n/2\rfloor}`$. Split $`\binom{n}{i} = \binom{n-1}{i} + \binom{n-1}{i-1}`$ and $`H_{n-i} = H_{n-1-i} + 1/(n-i)`$. Then (a), (b), (c), $`\binom{n-1}{i}/(n-i) = \binom{n}{i}/n`$ and $`\binom{n-1}{i-1}/i = \binom{n}{i}/n`$ give $`V(n) - V(n-1) = 2H_n/n + 2(-1)^n/n^2`$. The right-hand side $`R(n)`$ has the same increment, namely $`2H_n/n - 2/n^2 + [n \text{ even}]\cdot 4/n^2`$. Since $`V(0) = R(0) = 0`$, $`V = R`$.

For odd $`m`$, Lemma A minus its $`j = m`$ term gives $`\sum_{j=1}^{m-1}(-1)^{j-1}\binom{m}{j}H_j/j = H^{(2)}_m - H_m/m`$. Substituting $`i = m-j`$ and using $`(-1)^{m-1-i} = -(-1)^{i-1}`$ gives $`\sum_{j=1}^{m-1}(-1)^{j-1}\binom{m}{j}H_j/(m-j) = -V(m) = -(H_m^2 - H^{(2)}_m + H^{(2)}_k)`$.

**Step 4.** Substituting into (2) gives $`m\cdot m!\sum f = 2\zeta(2) - 3H^{(2)}_m + H^{(2)}_k`$. Then (1) gives

```math
m\cdot m!\sum_{n\ge1}\frac{S(n)}{P(n)} = 4H^{(2)}_{2k+1} - H^{(2)}_k - 2\zeta(2).
```

Finally, $`H^{(2)}_{2k+1} = \sum_{i=0}^{k}(2i+1)^{-2} + \tfrac14 H^{(2)}_k`$ and $`2\zeta(2) = \pi^2/3`$. $`\blacksquare`$

### 1.3 Checks

- `a195055_check.py`, independent of the proof: it decomposes $`S/P`$ fully into partial fractions, with triple poles. For $`k = 0, \dots, 10`$:
  - the coefficient of $`\zeta(3)`$ is $`0`$;
  - $`m\cdot m!`$ times the coefficient of $`\zeta(2)`$ is $`-2`$;
  - $`m\cdot m!`$ times the rational part is $`4\sum_{i\le k}(2i+1)^{-2}`$.

  The six listed values of $`c(k)`$ are reproduced, and direct numerical summation agrees to at least 45 digits.
- (a), (b), Lemma A and Lemma B hold in exact rationals for $`n \le 150`$.
- `a195055_pf.py`: the partial fractions of Step 2 are confirmed symbolically for $`m = 1, 3, \dots, 11`$, and (1) holds numerically for $`m = 1, \dots, 8`$.

---

## 2. A227463: e.g.f. $`A = \sinh(x e^{A})`$

### 2.1 Statement

The FORMULA section of A227463 (revision #33) contains:

> Conjectural 2-adic values: v_2(a(8\*n+1)) = 4\*n; v_2(a(8\*n+3)) = 4\*n+1; v_2(a(8\*n+5)) = 4\*n+2; v_2(a(8\*n+4)) = 8\*n+4. - _Peter Bala_, Sep 03 2026

**Theorem 2.** The four formulas hold for all $`n \ge 0`$. More precisely:

- $`v_2(a(m)) = m + v_2(m) - 2`$ whenever $`4 \mid m`$;
- $`v_2(a(m)) = (m-1)/2`$ whenever $`m \equiv 1, 3, 5 \pmod 8`$;
- $`v_2(a(m)) \ge (m+1)/2`$ when $`m \equiv 7 \pmod 8`$.

### 2.2 Set-up (also used in Section 3)

Let $`T(m,k)`$ be the number of partitions of an $`m`$-set into $`k`$ blocks of odd size, so that $`\sinh(x)^k/k! = \sum_m T(m,k)x^m/m!`$. From $`(\sinh^k)'' = k(k-1)\sinh^{k-2} + k^2\sinh^k`$,

```math
T(m,k) = T(m-2,k-2) + k^2\,T(m-2,k), \qquad T(0,0) = T(1,1) = 1. \qquad\text{(R)}
```

Put $`F_m(t) = m!\,[x^m]\,e^{t\sinh x} = \sum_k T(m,k)t^k`$; only $`k \equiv m \pmod 2`$ occurs.

**Bala's formula.** With $`u = xe^{A}`$, the equation becomes $`u = x e^{\sinh u}`$. Lagrange inversion gives $`[x^n]\sinh u = \frac1n[u^{n-1}]\cosh(u)e^{n\sinh u} = \frac1n[u^n]e^{n\sinh u}`$. Hence $`a(n) = F_n(n)/n`$. (Bala proves the same formula for A334856 in his note linked from that entry.)

**Even indices.** For even $`m`$ and $`k`$, (R) shows that $`T(m,k) = 2^{m-k}U(m,k)`$ with $`U`$ integral:

- $`U(m,k) = U(m-2,k-2) + (k/2)^2\,U(m-2,k)`$;
- $`U(m,0) = [m=0]`$, and $`U(m,2) = 1`$ for even $`m \ge 2`$.

### 2.3 Proof

**Indices divisible by 4.** For $`m = 2M`$,

```math
a(m) = \frac{2^m}{m}\sum_{l\ge1}U(2M,2l)\,M^{2l}.
```

If $`e = v_2(M) \ge 1`$, the $`l = 1`$ term is $`M^2`$, with valuation $`2e`$, and every term with $`l \ge 2`$ has valuation at least $`4e`$. So $`v_2(a(m)) = m - v_2(m) + 2e = m + v_2(m) - 2`$. For $`m = 8n+4`$ this is $`8n+4`$.

**Odd indices.** Let $`m = 2n+1`$, let $`t`$ be odd and put $`u = t^2`$.

*Lemma G.* $`F_{2n+1}(t)/t = (1+u)^n + 8\binom n2 u(1+u)^{n-2} + 8\binom n3 u^2(1+u)^{n-3} + R`$, with $`v_2(R) \ge n+1`$.

*Proof.*

1. By (R), $`\sum_m T(m,2r+1)z^m = z^{2r+1}/\prod_{i=0}^{r}(1-(2i+1)^2z^2)`$. So $`F_{2n+1}(t)/t = \sum_r u^r h_{n-r}(a_0,\dots,a_r)`$, where $`a_i = (2i+1)^2`$ and $`h`$ is the complete homogeneous symmetric polynomial.
2. Write $`a_i = 1 + 8T_i`$ with $`T_i = i(i+1)/2`$. Expanding $`\prod_i(1 - w - 8T_iw)^{-1} = \sum_j 8^j h_j(T)\,w^j(1-w)^{-r-1-j}`$ gives $`h_N(a_0,\dots,a_r) = \sum_j 8^j h_j(T_0,\dots,T_r)\binom{N+r}{r+j}`$. Hence $`F/t = \sum_j 8^j\sum_r \binom{n}{r+j}H_j(r)u^r`$, where $`H_j(r) = h_j(T_0,\dots,T_r)`$.
3. $`H_j`$ is a polynomial in $`r`$ of degree $`3j`$ with leading coefficient $`1/(6^j j!)`$, since $`H_j(r) - H_j(r-1) = T_rH_{j-1}(r)`$. Because $`T_{-s} = T_{s-1}`$, the values $`K_j(s) = H_j(-s-1)`$ satisfy the recursion of $`(-1)^je_j(T_0,\dots,T_{s-1})`$, with the same initial values. Since $`T_0 = 0`$, this vanishes for $`s \le j`$. So $`H_j(r) = 0`$ for $`r = -1, \dots, -(j+1)`$, and $`\sum_r\binom{n}{r+j}H_j(r)u^r = u^{-j}\sum_{s=0}^{n}\binom ns P_j(s)u^s`$ with $`P_j(s) = H_j(s-j)`$.
4. Write $`P_j(s) = \sum_i p_{j,i}\binom si`$. The $`p_{j,i}`$ are integers, because $`P_j`$ is integer-valued. They vanish for $`i < j`$, because $`P_j(0) = \dots = P_j(j-1) = 0`$, and for $`i > 3j`$. The top one is $`p_{j,3j} = (3j)!/(6^jj!) = \prod_{l=1}^{j}\binom{3l-1}{2}`$, which is even for $`j \ge 2`$ because of the factor $`\binom52 = 10`$.
5. Since $`\sum_s\binom ns\binom si u^s = \binom ni u^i(1+u)^{n-i}`$,

```math
\frac{F_{2n+1}(t)}{t} = \sum_j 8^j u^{-j}\sum_{i=j}^{3j}p_{j,i}\binom ni u^i(1+u)^{n-i}.
```

$`j = 0`$ gives $`(1+u)^n`$. $`j = 1`$ has $`P_1(s) = \binom{s+1}{3} = \binom s2 + \binom s3`$, which gives the two displayed terms. Since $`u \equiv 1 \pmod 8`$, $`v_2(1+u) = 1`$. So the $`(j,i)`$ piece has valuation at least $`n + (3j-i) + v_2(p_{j,i})`$, which is at least $`n+1`$ for every $`j \ge 2`$. $`\square`$

*Conclusion.* In Lemma G:

- $`v_2((1+u)^n) = n`$;
- the $`\binom n2`$ term has valuation at least $`n+1`$;
- the $`\binom n3`$ term has valuation $`n + v_2\binom n3`$, and $`\binom n3`$ is odd if and only if $`n \equiv 3 \pmod 4`$.

Hence $`v_2(F_{2n+1}(t)) = n`$ for every odd $`t`$ whenever $`n \not\equiv 3 \pmod 4`$, and $`v_2(F_{2n+1}(t)) \ge n+1`$ when $`n \equiv 3 \pmod 4`$. With $`t = m`$, this gives $`v_2(a(m)) = (m-1)/2`$ for $`m \equiv 1, 3, 5 \pmod 8`$, that is $`4n`$, $`4n+1`$ and $`4n+2`$ for $`m = 8n+1, 8n+3, 8n+5`$. $`\blacksquare`$

---

## 3. A334856: e.g.f. $`A = \sin(x e^{A})`$

### 3.1 Statement

The FORMULA section of A334856 (revision #25) contains:

> Conjectural 2-adic values: v_2(a(8\*n+4)) = 8\*n + 4; v_2(a(8\*n+2)) = 8\*n + p(n) where {p(n)}n>=1 is the periodic sequence [2, 1, 1, 2, 1, 1, 2, 1, 1, ...]; v_2(a(8\*n+6)) = 8\*n + q(n) where {q(n)}n>=1 is the periodic sequence [5, 6, 5, 5, 6, 5, 5, 6, 5, ...]. - _Peter Bala_, Sep 06 2026

**Theorem 3.** The three formulas hold, the last two for $`n \ge 1`$ as stated. More precisely:

- $`v_2(a(m)) = m + v_2(m) - 2`$ when $`4 \mid m`$;
- $`v_2(a(m)) = m - 1 + [M \equiv 2 \pmod 3]`$ when $`m = 2M`$ with $`M`$ odd.

### 3.2 Proof

The Lagrange step of Section 2.2 (Bala's Proposition 1) gives $`a(n) = (n-1)!\,[u^n]\,e^{n\sin u}`$. Since $`\sin u = -i\sinh(iu)`$, $`a(n) = i^nF_n(-in)/n`$. For $`m = 2M`$,

```math
a(m) = (-1)^M\frac{2^m}{m}V(M), \qquad V(M) = \sum_{l\ge1}U(2M,2l)(-M^2)^l.
```

**$`4 \mid m`$.** Exactly as in Section 2.3: $`v_2(a(m)) = m + v_2(m) - 2`$, which is $`8n+4`$ for $`m = 8n+4`$.

**$`M`$ odd.** Then $`v_2(a(m)) = m - 1 + v_2(V(M))`$.

*Lemma F.* For odd $`M`$, $`V(M) \equiv F_{M+1} - 2F_M \pmod 4`$, where $`F_n`$ are the Fibonacci numbers.

*Proof.*

- By the recursion for $`U`$, $`\sum_M U(2M,2l)w^M = w^l/\prod_{i=1}^{l}(1-i^2w)`$.
- Since $`M^2 \equiv 1 \pmod 8`$, $`V(M) \equiv [w^M]\sum_{l\ge0}(-1)^lw^l/\prod_{i\le l}(1-i^2w) \pmod 8`$.
- Modulo 4, $`i^2 \equiv [i \text{ odd}]`$, so $`\prod_{i=1}^{l}(1-i^2w) \equiv (1-w)^{\lceil l/2\rceil}`$. Two power series with constant term 1 that agree modulo 4 have inverses that agree modulo 4.
- Pairing $`l = 2p-1`$ with $`l = 2p`$, $`\sum_l(-1)^lw^l(1-w)^{-\lceil l/2\rceil} = 1 - \sum_{p\ge1}w^{2p-1}(1-w)^{1-p} = (1-2w)/(1-w-w^2)`$. $`\square`$

Fibonacci numbers modulo 4 have period 6: $`0, 1, 1, 2, 3, 1`$. For odd $`M`$:

- if $`M \equiv 1`$ or $`3 \pmod 6`$, then $`F_{M+1} - 2F_M`$ is odd;
- if $`M \equiv 5 \pmod 6`$, then $`F_{M+1} \equiv 0`$ and $`F_M \equiv 1 \pmod 4`$, so $`V(M) \equiv 2 \pmod 4`$.

So $`v_2(a(m)) = m - 1 + [M \equiv 2 \pmod 3]`$:

- For $`m = 8n+2`$, $`M = 4n+1 \equiv n+1 \pmod 3`$. This gives $`v_2(a(m)) = 8n + 1 + [n \equiv 1 \pmod 3] = 8n + p(n)`$.
- For $`m = 8n+6`$, $`M = 4n+3 \equiv n \pmod 3`$. This gives $`v_2(a(m)) = 8n + 5 + [n \equiv 2 \pmod 3] = 8n + q(n)`$. $`\blacksquare`$

### 3.3 Checks for Sections 2 and 3

`twoadic_check.py` computes $`y_m = m!\,[x^m]\,e^{tf(x)}`$ with $`f = \sinh`$ or $`\sin`$ from $`y' = tf'(x)y`$, which gives $`y_{m+1} = t\sum_{j \text{ even}}(\pm1)^{j/2}\binom mj y_{m-j}`$. It takes $`a(n) = y_n/n`$ at $`t = n`$. This route does not use $`T`$, $`U`$ or any lemma above. For all indices up to 520:

- the computed terms agree with the DATA of both entries;
- every conjectured valuation holds, with no failures.

---

## 4. Credit and prior work

- The three conjectures, and the Lagrange-inversion formula for $`a(n)`$ (proved in Bala's note on A334856), are due to Peter Bala.
- The methods are elementary: summation by parts, partial fractions and classical binomial–harmonic sums for Section 1; the odd-block partition recurrence, symmetric functions and a Fibonacci congruence for Sections 2–3.
- Prior-work search, last run on 2 Dec 2026:
  - OEIS revision histories: the edits to A195055 after Bala's conjecture (#84–#87, up to Nov 30) add no proof, and the other two entries have not been edited since September.
  - Bala's note on A334856 treats supercongruences, not 2-adic values.
  - lefttosolve.com: no pages for the three entries.
  - GitHub issues, pull requests and code search: nothing relevant.

  We found no earlier proof of any of the three conjectures.
