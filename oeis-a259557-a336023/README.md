# Proofs of two OEIS conjectures: A259557 (Peter Bala) and A336023 (Le Duy Phuc)

Status: not peer reviewed, prepared with assistance from Claude (Anthropic). Each step below was checked by a separate referee pass and by the program `verify.py`.

Files in this folder:

- `README.md`: the statements, the proofs, the numerical checks and the prior-work search.
- `verify.py`: one self-contained verification program (Python 3 and mpmath).
- `verify_output.txt`: its output, produced with `python3 verify.py b336023.txt`, where `b336023.txt` is the OEIS b-file of A336023.

---

## 1. A259557, a(n) = binomial(4n-1, 2n)

### 1.1 Statement

The FORMULA section of [A259557](https://oeis.org/A259557) (revision #41, approved Nov 28 2026) contains:

> Conjecture: for n >= 1, a(n) = Sum_{j = -n..n} binomial(2\*n, n+j)^2 \* j \* (H(n+j) - H(n-j)), where H(n) = Sum_{i = 1..n} 1/i denotes the n-th harmonic number. - _Peter Bala_, Nov 27 2026

The conjecture is true. It is the case $`N = 2n`$ of the following identity.

**Theorem 1.** For every integer $`N \ge 1`$,

```math
S(N) := \sum_{k=0}^{N} \binom{N}{k}^{2} (2k-N)\, H_k = \binom{2N-1}{N}.
```

### 1.2 Proof of Theorem 1

Fix $`N \ge 1`$. For a complex variable $`x`$ and an integer $`k \ge 0`$, write $`\binom{x}{k} = x(x-1)\cdots(x-k+1)/k!`$. This is a polynomial in $`x`$ of degree $`k`$. At integers $`x \ge 0`$ it is the usual binomial coefficient, and it is $`0`$ when $`0 \le x < k`$.

Step 1 (a polynomial identity). For integers $`M \ge 0`$ put

```math
G(M) = \sum_{k=0}^{N} \binom{N}{k}\binom{M}{k}(2k-N).
```

By Vandermonde's convolution, $`\sum_k \binom{N}{k}\binom{M}{M-k} = \binom{N+M}{N}`$. Since $`k\binom{N}{k} = N\binom{N-1}{k-1}`$, the same convolution gives $`\sum_k k\binom{N}{k}\binom{M}{k} = N\binom{N+M-1}{M-1} = N\binom{N+M-1}{N}`$. This holds also for $`M = 0`$, where both sides are $`0`$. Therefore

```math
G(M) = 2N\binom{N+M-1}{N} - N\binom{N+M}{N} \qquad (M = 0, 1, 2, \dots).
```

Both sides are polynomials in $`M`$. The left side has degree at most $`N`$ (it is a combination of $`\binom{M}{k}`$, $`k \le N`$), and so does the right side. They agree at infinitely many points, so they are equal as polynomials. In particular their derivatives agree at $`M = N`$.

Step 2 (the derivative of a binomial coefficient). For $`0 \le k \le m`$,

```math
\frac{d}{dx}\binom{x}{k}\Big|_{x=m} = \binom{m}{k}\sum_{i=0}^{k-1}\frac{1}{m-i} = \binom{m}{k}\,(H_m - H_{m-k}).
```

None of the factors $`m - i`$ vanishes, because $`i \le k-1 < m`$. In Step 3 this is applied with $`m = N`$ and $`k \le N`$, and to $`\binom{x}{N}`$ at $`x = 2N-1`$ and at $`x = 2N`$. In every case $`k \le m`$.

Step 3 (differentiate at $`M = N`$). The left side gives

```math
G'(N) = \sum_{k=0}^{N}\binom{N}{k}^2(2k-N)\,(H_N - H_{N-k}).
```

The substitution $`k \mapsto N-k`$ leaves $`\binom{N}{k}^2`$ unchanged and changes the sign of $`2k-N`$. Hence $`\sum_k \binom{N}{k}^2 (2k-N) = 0`$, and the term with $`H_N`$ vanishes. The same substitution turns $`-\sum_k \binom{N}{k}^2(2k-N)H_{N-k}`$ into $`\sum_k \binom{N}{k}^2(2k-N)H_k`$. So $`G'(N) = S(N)`$.

The right side gives

```math
2N\binom{2N-1}{N}(H_{2N-1} - H_{N-1}) - N\binom{2N}{N}(H_{2N} - H_N).
```

Use $`2\binom{2N-1}{N} = \binom{2N}{N}`$ and $`(H_{2N-1} - H_{N-1}) - (H_{2N} - H_N) = \frac{1}{N} - \frac{1}{2N} = \frac{1}{2N}`$. The right side equals $`N\binom{2N}{N}\cdot\frac{1}{2N} = \frac12\binom{2N}{N} = \binom{2N-1}{N}`$. This proves Theorem 1. $`\square`$

### 1.3 Proof of the conjecture

Let $`n \ge 1`$, $`N = 2n`$ and $`k = n + j`$. As $`j`$ runs over $`-n, \dots, n`$, $`k`$ runs over $`0, \dots, N`$. Then $`\binom{2n}{n+j} = \binom{N}{k}`$, $`j = (2k-N)/2`$ and $`H_{n+j} - H_{n-j} = H_k - H_{N-k}`$. Bala's sum equals

```math
\frac12\sum_{k=0}^{N}\binom{N}{k}^2(2k-N)H_k \;-\; \frac12\sum_{k=0}^{N}\binom{N}{k}^2(2k-N)H_{N-k}.
```

By the substitution $`k \mapsto N-k`$ the second sum equals $`-S(N)`$. So Bala's sum is $`S(2n) = \binom{4n-1}{2n} = a(n)`$. $`\square`$

For odd $`N`$, Theorem 1 is the same statement with half-integer $`j`$.

Remark. By the classical identity $`\sum_k \binom{N}{k}^2 H_k = \binom{2N}{N}(2H_N - H_{2N})`$, Theorem 1 is equivalent to

```math
\sum_{k=0}^{N} k\binom{N}{k}^2 H_k = \tfrac14\binom{2N}{N}\bigl(1 + 2N(2H_N - H_{2N})\bigr).
```

Differentiating a binomial identity with respect to an upper parameter is a standard way to obtain harmonic-number sums. Theorem 1 may therefore already be in the literature. A short search did not find it stated explicitly.

---

## 2. A336023, a(0) = a(1) = a(2) = 1, a(n) = (1/2) Sum_{k=0..n-2} binomial(n-2, k) a(k) a(n-k-2)

### 2.1 Statement

The FORMULA section of [A336023](https://oeis.org/A336023) (revision #27, approved Nov 28 2026) contains:

> a(n) ~ n! \* c \* d^n \* n, where d = 0.3327497845052484431663758951399704951054382840130942017786917698589406... is the root of the equation WeierstrassP(1/d, -1/12, 1/432) = 1/12 and c = 1.32866902905947132298206039595972284396998740457110699720662454969901375... - _Vaclav Kotesovec_, Jul 05 2020, updated Nov 28 2020

> d = 3^(3/4)\*(u^2 + 1)^(1/4)/(4\*K(m)), where u = phi^(1/3) - phi^(-1/3) is the real root of u^3 + 3\*u - 1 = 0, m = 1/2 - sqrt(3)\*u/(4\*sqrt(u^2 + 1)), phi = A001622, and K(m) = EllipticK(m) is the complete elliptic integral of the first kind with parameter m; i.e., 1/d is one third of the real period of WeierstrassP(z, -1/12, 1/432). Conjecture: c = 12\*d^2 (agrees with all digits above). - _Le Duy Phuc_, Nov 28 2026

In the history, Kotesovec notes (Nov 28 2026) that 2000 terms agree with $`c = 12d^2`$ numerically. The entry gives $`c`$ only through its digits, as the constant in the asymptotic formula. So the conjecture is the claim that $`a(n) \sim 12d^2\, n!\, d^n\, n`$.

The conjecture is true, with an exponentially small relative error:

**Theorem 2.** Let $`\wp(z) = \wp(z; g_2, g_3)`$ with $`g_2 = -\frac1{12}`$ and $`g_3 = \frac1{432}`$. Let $`T`$ be its real period and $`d = 3/T`$. Then the e.g.f. $`A(x) = \sum_n a(n)x^n/n!`$ equals $`12\,\wp(T/3 - x)`$, and

```math
a(n) = 12\,d^2\; n!\,(n+1)\,d^n\,\bigl(1 + O(\theta^n)\bigr), \qquad \theta = \frac{T/3}{\sqrt{T^2/36 + Y^2}} = 0.565074\ldots,
```

where $`2Y`$ is the smallest positive imaginary period of $`\wp`$. In particular $`a(n) \sim n!\, c\, d^n\, n`$ with $`c = 12 d^2`$.

Here $`d = 3/T`$ agrees with both descriptions of $`d`$ in the entry. It is the smallest positive solution of $`\wp(1/d) = 1/12`$ (Step 6). Phuc's closed form also equals $`3/T`$ (Section 2.4).

### 2.2 Proof of Theorem 2

Write $`f(t) = 4t^3 - g_2 t - g_3 = 4t^3 + \frac{t}{12} - \frac{1}{432}`$. Then $`\wp'^2 = f(\wp)`$ and $`\wp'' = 6\wp^2 - g_2/2 = 6\wp^2 + \frac1{24}`$. Let $`L`$ be the period lattice.

Step 1 (the differential equation). With $`A(x) = \sum_{n \ge 0} a(n)x^n/n!`$ we have $`A''(x) = \sum_{m\ge0} a(m+2)x^m/m!`$ and $`A(x)^2 = \sum_m \bigl(\sum_k \binom{m}{k}a(k)a(m-k)\bigr)x^m/m!`$. The recurrence is the case $`m = n-2 \ge 1`$ of $`a(m+2) = \frac12[\,x^m/m!\,]A^2`$. For $`m = 0`$, the prescribed value $`a(2) = 1`$ equals $`\frac12(1 + a(0)^2)`$. Hence, as formal power series,

```math
A'' = \tfrac12\,(1 + A^2), \qquad A(0) = A'(0) = 1.
```

Because the right side involves only coefficients of lower index, these conditions determine every coefficient. So $`A`$ is the unique formal power series solution. This agrees with the entry's formula $`A = 1 + x + x^2/4 + \frac12\iint A^2`$.

Step 2 (the cubic and the lattice). The discriminant is $`\Delta = g_2^3 - 27g_3^2 = -\frac{5}{6912} < 0`$. Since $`f'(t) = 12t^2 + \frac1{12} > 0`$, $`f(0) = -\frac1{432}`$ and $`f(\frac1{12}) = \frac1{144}`$, $`f`$ has exactly one real root $`e_1`$, and $`0 < e_1 < \frac1{12}`$. In fact $`e_1 = u/12 = 0.0268487795\ldots`$ with $`u^3 + 3u - 1 = 0`$, because $`f(u/12) = (u^3 + 3u - 1)/432`$.

Since $`g_2`$ and $`g_3`$ are real, $`\bar L = L`$ and $`\wp(\bar z) = \overline{\wp(z)}`$. For $`\lambda \in L`$ the numbers $`\lambda + \bar\lambda`$ and $`\lambda - \bar\lambda`$ lie in $`L`$. Since $`L`$ contains points on neither axis, $`L \cap \mathbb R`$ and $`L \cap i\mathbb R`$ are both nonzero. Hence $`L \cap \mathbb R = T\mathbb Z`$ and $`L \cap i\mathbb R = 2iY\mathbb Z`$ for some $`T, Y > 0`$, and $`L_0 = T\mathbb Z + 2iY\mathbb Z`$ satisfies $`2L \subset L_0 \subset L`$.

Write $`\lambda \in L`$ as $`(aT + 2ibY)/2`$ with integers $`a, b`$. If $`a`$ is even, then $`\lambda - aT/2 = ibY \in L \cap i\mathbb R`$, so $`b`$ is even. Likewise, $`b`$ even forces $`a`$ even. Hence $`[L : L_0] \le 2`$.

If $`L = L_0`$, then each half-period $`T/2`$, $`iY`$, $`T/2 + iY`$ is congruent to its own conjugate. Then $`\wp`$ would be real at all three, and $`f`$ would have three distinct real roots, contradicting $`\Delta < 0`$. So some $`\lambda \in L`$ has $`a`$ and $`b`$ both odd. Subtracting an element of $`L_0`$ gives $`w := T/2 + iY \in L`$, and $`L = \mathbb Z w + \mathbb Z\bar w`$ is rhombic:

```math
L = \{\, \tfrac{s}{2}T + itY \;:\; s, t \in \mathbb Z,\ s \equiv t \pmod 2 \,\}.
```

The zeros of $`\wp'`$ are the points of $`\frac12 L \setminus L`$. On the real axis these are the points of $`\frac{T}{2}\mathbb Z`$ not in $`T\mathbb Z`$, and on the imaginary axis the points of $`iY\mathbb Z`$ not in $`2iY\mathbb Z`$.

Step 3 (the two periods, and Y > T/2). On $`(0, T/2]`$, $`\wp`$ is real, $`\wp(x) \to +\infty`$ as $`x \to 0^+`$, and $`\wp' \ne 0`$ on $`(0, T/2)`$. So $`\wp`$ decreases strictly from $`+\infty`$ to $`\wp(T/2)`$, a real root of $`f`$, that is, $`e_1`$.

On the imaginary axis, $`y \mapsto \wp(iy)`$ is real, because $`\overline{\wp(iy)} = \wp(-iy) = \wp(iy)`$. It equals $`-y^{-2} + O(y^2)`$, its derivative $`i\wp'(iy)`$ does not vanish on $`(0, Y)`$, and $`\wp(iY)`$ is a real root of $`f`$. So it increases from $`-\infty`$ to $`e_1`$, and $`(d\wp(iy)/dy)^2 = -f(\wp(iy))`$. Hence

```math
\frac{T}{2} = \int_{e_1}^{\infty}\frac{dt}{\sqrt{f(t)}} = \int_0^\infty\frac{dv}{\sqrt{v\,g(v)}}, \qquad
Y = \int_{-\infty}^{e_1}\frac{dt}{\sqrt{-f(t)}} = \int_0^\infty\frac{dv}{\sqrt{v\,h(v)}},
```

where $`f(e_1 + v) = v\,g(v)`$ and $`-f(e_1 - v) = v\,h(v)`$, with

```math
g(v) = 4v^2 + 12e_1 v + 12e_1^2 + \tfrac1{12}, \qquad h(v) = 4v^2 - 12e_1 v + 12e_1^2 + \tfrac1{12} = 4\bigl(v - \tfrac32 e_1\bigr)^2 + 3e_1^2 + \tfrac1{12}.
```

Since $`e_1 > 0`$, $`0 < h(v) < g(v)`$ for $`v > 0`$, and therefore $`Y > T/2`$. Numerically $`T/2 = 4.5078917248\ldots`$ and $`Y = 5.1016602766\ldots`$, so $`T = 9.0157834496\ldots`$. These values agree to 80 digits with the formulas $`T/2 = K(m)/\sqrt{H}`$ and $`Y = K(1-m)/\sqrt{H}`$ for $`\Delta < 0`$ in Abramowitz and Stegun, §18.9, where $`H = \sqrt{3e_1^2 - g_2/4}`$ and $`m = \frac12 - \frac{3e_1}{4H} = 0.36721\ldots`$. The proof does not use those formulas.

Step 4 (the base point). By Step 3 there is a unique $`\rho \in (0, T/2)`$ with $`\wp(\rho) = \frac1{12}`$. Then $`\wp'(\rho)^2 = f(\frac1{12}) = \frac1{144}`$ and $`\wp'(\rho) < 0`$, so $`\wp'(\rho) = -\frac1{12}`$. Also $`\wp''(\rho) = \frac{6}{144} + \frac{1}{24} = \frac1{12}`$.

Step 5 (the closed form). Put $`U(x) = 12\,\wp(\rho - x)`$. It is holomorphic near $`x = 0`$, because $`\rho \notin L`$. It satisfies

```math
U'' = 12\,\wp''(\rho - x) = 72\,\wp(\rho-x)^2 + \tfrac12 = \tfrac12(1 + U^2), \qquad U(0) = 1, \quad U'(0) = -12\,\wp'(\rho) = 1.
```

By the uniqueness in Step 1, the Taylor series of $`U`$ at $`0`$ is $`A`$. So $`A(x) = 12\,\wp(\rho - x)`$ is meromorphic in the whole plane. Its poles are the points $`\rho - \lambda`$ with $`\lambda \in L`$. Each pole is double with principal part $`12/(x - \rho + \lambda)^2`$ and no residue, because $`\wp(z) = z^{-2} + O(z^2)`$.

Step 6 (rho = T/3). Since $`\wp'(\rho) \ne 0`$, the duplication formula $`\wp(2z) = \frac14\bigl(\wp''(z)/\wp'(z)\bigr)^2 - 2\wp(z)`$ applies at $`z = \rho`$. It gives

```math
\wp(2\rho) = \tfrac14\cdot 1 - \tfrac{2}{12} = \tfrac1{12} = \wp(\rho).
```

Since $`\wp`$ is even of order 2, $`\wp(a) = \wp(b)`$ implies $`a \equiv \pm b \pmod L`$. So $`\rho \in L`$ or $`3\rho \in L`$. The first is impossible, because $`0 < \rho < T/2`$. Hence $`3\rho \in L \cap \mathbb R = T\mathbb Z`$, and $`0 < 3\rho < 3T/2`$ forces $`\rho = T/3`$.

Equivalently, $`t = \frac1{12}`$ is a root of the 3-division polynomial $`3t^4 - \frac32 g_2 t^2 - 3g_3 t - \frac{g_2^2}{16} = 3t^4 + \frac{t^2}{8} - \frac{t}{144} - \frac1{2304}`$. Indeed $`3 + 18 - 12 - 9 = 0`$ over the common denominator $`20736`$. Phuc's history comment calls $`\rho`$ a 3-torsion point.

Thus $`1/d = \rho = T/3`$ is the radius of convergence of $`A`$. It is also the smallest positive solution of $`\wp(x) = \frac1{12}`$: on $`(0, T]`$ the solutions are $`T/3`$ and $`2T/3`$.

Step 7 (the dominant pole is unique). Let $`\lambda = \frac{s}{2}T + itY \ne 0`$ with $`s \equiv t \pmod 2`$. Then

```math
|\rho - \lambda|^2 = T^2\bigl(\tfrac13 - \tfrac{s}{2}\bigr)^2 + t^2Y^2 .
```

- If $`s = 0`$, then $`|t| \ge 2`$ and the value is at least $`\frac{T^2}{9} + 4Y^2 > \rho^2`$.
- If $`s = 1`$, then $`|t| \ge 1`$ and the value is at least $`\frac{T^2}{36} + Y^2`$. This exceeds $`\rho^2 = \frac{T^2}{9}`$ because $`Y > T/2 > T/(2\sqrt3)`$.
- If $`s \ge 2`$ or $`s \le -1`$, the value is at least $`\frac49 T^2 = 4\rho^2`$.

So $`x = \rho`$ is the only singularity of $`A`$ in $`|x| \le \rho`$. The next singularities are the two poles $`x_\pm = -T/6 \mp iY`$, of modulus

```math
R_2 = \sqrt{T^2/36 + Y^2} = 5.31834901\ldots > \rho = 3.00526115\ldots .
```

Using $`Y > T/2`$ once more, every other pole has modulus at least $`2\rho`$. The pole $`x = -2T/3`$ attains this.

Step 8 (transfer to the coefficients). The function $`A(x) - 12/(\rho - x)^2`$ is holomorphic in $`|x| < R_2`$. Since $`12/(\rho - x)^2 = 12\sum_n (n+1)\rho^{-n-2}x^n`$, Cauchy's estimate gives, for every $`r < R_2`$,

```math
\frac{a(n)}{n!} = 12\,(n+1)\,\rho^{-n-2} + O(r^{-n}).
```

Subtracting the principal parts at $`x_\pm`$ as well leaves a function holomorphic in $`|x| < 2\rho`$. Hence the error term is $`24(n+1)\,\mathrm{Re}\,(x_+^{-n-2}) + O(r'^{-n})`$ for every $`r' < 2\rho`$, which is $`O(n R_2^{-n})`$. With $`\rho = 1/d`$ this gives

```math
a(n) = 12\,d^2\; n!\,(n+1)\,d^n\,\bigl(1 + O(\theta^n)\bigr), \qquad \theta = \rho/R_2 = 0.5650740752\ldots,
```

and hence $`a(n) \sim n!\,c\,d^n\,n`$ with $`c = 12d^2`$. In the form $`n!\,c\,d^n\,n`$ the relative error is $`1/n + O(\theta^n)`$. $`\square`$

### 2.3 Relation to the formulas already in the entry

The closed form $`A(x) = 12\wp(T/3 - x)`$ is not new as a formula, although it was not proved in the entry.

- Kotesovec (Jul 05 2020) gives the e.g.f. as `12^(1/3) * WeierstrassP((x + c)/12^(1/3), {-12^(1/3), 1/3})` with `c = 6.0105...`. By homogeneity, $`\wp(\mu z;\mu^{-4}g_2,\mu^{-6}g_3) = \mu^{-2}\wp(z; g_2, g_3)`$ with $`\mu = 12^{-1/3}`$. So his formula is $`12\,\wp(x + c; -\frac1{12}, \frac1{432})`$, and his $`c`$ equals $`2T/3`$ to all printed digits. Since $`\wp`$ is even and $`T`$-periodic, this is $`12\wp(T/3 - x)`$.
- Jan Mangaldan's Mathematica line (Nov 27 2020) uses $`1 + 72(\wp - \wp')/(1 - 12\wp)^2`$ evaluated at $`x`$. By the addition theorem with $`\wp(-\rho) = \frac1{12}`$ and $`\wp'(-\rho) = \frac1{12}`$, this equals $`12\wp(x - \rho)`$.

What is new here is a proof that the e.g.f. is this function (Steps 1 to 6), the uniqueness of the dominant singularity (Step 7) and the transfer (Step 8). Together these prove $`c = 12d^2`$ and also Kotesovec's asymptotic form itself.

### 2.4 Phuc's closed form for d

Phuc's formula for $`d`$ is $`3/T`$ written with the Abramowitz–Stegun expression for $`T`$. With $`e_1 = u/12`$ we get $`H^2 = 3e_1^2 + \frac1{48} = \frac{u^2+1}{48}`$, $`m = \frac12 - \frac{3e_1}{4H} = \frac12 - \frac{\sqrt3\,u}{4\sqrt{u^2+1}}`$, and

```math
\frac{3}{T} = \frac{3\sqrt H}{2K(m)} = \frac{3^{3/4}(u^2+1)^{1/4}}{4K(m)} .
```

The proof of Theorem 2 does not depend on this formula. `verify.py` checks it to 80 digits.

---

## 3. Numerical checks

`verify.py` runs in about 3 seconds (Python 3.13, mpmath 1.3.0). Its full output is in `verify_output.txt`. It checks the following.

A259557, exact rational arithmetic throughout:

- Bala's sum equals $`\binom{4n-1}{2n}`$ for $`n = 1, \dots, 100`$, including all 21 DATA terms.
- Theorem 1 holds for $`N = 1, \dots, 200`$.
- For $`N = 1, \dots, 30`$: the polynomial identity for $`G(M)`$ holds coefficient by coefficient, the derivative formula of Step 2 holds for every $`k \le N`$, and $`G'(N) = \binom{2N-1}{N}`$.

A336023:

- The recurrence reproduces the 28 DATA terms and the whole b-file ($`n \le 500`$).
- The e.g.f. satisfies $`A'' = \frac12(1+A^2)`$ and the first integral $`A'^2 = A^3/3 + A - \frac13`$ exactly, for coefficients up to order 79.
- Exact arithmetic: $`\Delta = -5/6912`$; $`f(0) < 0 < f(\frac1{12}) = \frac1{144}`$; the 3-division polynomial vanishes at $`\frac1{12}`$.
- With mpmath at 90 digits: $`T/2`$ and $`Y`$ from the integrals of Step 3, and $`\int_{1/12}^\infty dt/\sqrt{f(t)} = T/3`$, which is $`\wp(T/3) = \frac1{12}`$ (agreement to 80 digits). Also $`Y/(T/2) = 1.1317\ldots`$, and the Abramowitz–Stegun formulas and Phuc's formula agree to 80 digits.
- $`d = 3/T`$ agrees with all 70 printed digits of $`d`$, and $`12d^2`$ with all 71 printed digits of $`c`$.
- An independent theta-function construction of $`\wp`$ for the lattice $`\mathbb Z T + \mathbb Z(T/2 + iY)`$ satisfies $`\wp'^2 = 4\wp^3 + \wp/12 - 1/432`$. It gives $`\wp(T/3) = \frac1{12}`$ and $`\wp'(T/3) = -\frac1{12}`$. Its values of $`12\wp(T/3 - x)`$ match the e.g.f. partial sums at five real and complex points to about 57 digits, which is the truncation error.
- Kotesovec's constant $`6.0105\ldots`$ equals $`2T/3`$, and Mangaldan's expression equals $`12\wp(T/3 - x)`$.
- Asymptotics, with $`\text{main} = 12(n+1)d^{n+2}n!`$:

| $`n`$ | $`a(n)/\text{main} - 1`$ | after subtracting the poles $`x_\pm`$ | after also subtracting $`x = -2T/3`$ | $`\theta^n`$ |
|---:|---:|---:|---:|---:|
| 20 | $`-6.8\cdot10^{-6}`$ | $`2.4\cdot10^{-7}`$ | $`4.4\cdot10^{-11}`$ | $`1.1\cdot10^{-5}`$ |
| 100 | $`6.1\cdot10^{-26}`$ | $`2.0\cdot10^{-31}`$ | $`-8.3\cdot10^{-50}`$ | $`1.6\cdot10^{-25}`$ |
| 300 | $`-3.0\cdot10^{-76}`$ | $`1.2\cdot10^{-91}`$ | $`-8.6\cdot10^{-146}`$ | $`4.3\cdot10^{-75}`$ |
| 500 | $`-5.4\cdot10^{-125}`$ | $`7.6\cdot10^{-152}`$ | $`-8.6\cdot10^{-242}`$ | $`1.1\cdot10^{-124}`$ |

Each column decays at the rate the pole geometry predicts: $`\theta^n`$, then $`2^{-n}`$, then $`(\rho/9.08)^n`$.

To rerun: `python3 verify.py` (or `python3 verify.py b336023.txt` with the b-file from https://oeis.org/A336023/b336023.txt).

---

## 4. Prior work

Searches made on 2 Dec 2026 between 16:49 and 17:01 UTC. The last check, at 17:01 UTC, re-fetched both entries and histories (unchanged) and repeated the GitHub issue and pull-request search (no hits).

- OEIS entries and histories (https://oeis.org/history?seq=A259557, https://oeis.org/history?seq=A336023). A259557 is unchanged since Bala's conjecture (revision #39, Nov 27 2026; approved as #41, Nov 28 2026). A336023 is unchanged since revision #27 (Nov 28 2026). That revision has Phuc's conjecture (#20, Nov 27 2026, EST) and Kotesovec's numerical confirmation (#24). Neither entry has a proof or a pending edit.
- GitHub: code search, and issue and pull-request search, for `A259557`, `A336023` and `oeis-a259557`, `oeis-a336023`. Repository-scoped searches covered s66lem/conjectures, the-omega-institute/trureturing, lefttosolve2/open-math-agents, Estereg/math-results, user Crazykimwipe, user cdev9 (oeis-proof-notes) and truth-mines. Topical searches covered Phuc and Weierstrass, and Bala and harmonic numbers. The only hits for the bare A-numbers are copies of the sequence data (joeis, LODA, sequencelib, benchmark files) and unrelated strings. None contains a proof.
- Web search for the A-numbers with "proof", and for Theorem 1 as a harmonic-number identity: nothing relevant. The 2026 arXiv surveys of OEIS conjectures (arXiv:2607.24832, arXiv:2608.11941) predate both conjectures.

## 5. Status

Not peer reviewed. Prepared with assistance from Claude (Anthropic). The statements are quoted from the OEIS entries as of 2 Dec 2026, and the conjectures are due to Peter Bala (A259557) and Le Duy Phuc (A336023).
