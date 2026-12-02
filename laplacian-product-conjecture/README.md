# Laplacian Nordhaus–Gaddum products: Conjecture 20 of Chen, Guo, Li and Wang

This note is about a conjectured upper bound on the product of the k-th largest Laplacian eigenvalue of a graph and that of its complement. The conjecture is false. It was first refuted by an anonymous preprint of 4 November 2026 (details below). This note adds:

- failure at rank 7, the one rank from 6 upwards that the preprint does not reach;
- an exact product formula for the preprint's construction with any regular 0/1 matrix;
- failure on the boundary curve where the preprint's design-free bound only gives equality;
- proofs that the inequality holds for all threshold graphs and for all complete multipartite graphs.

Everything is proved below. The proofs are checked by an exact program, `verify_exact.py`, whose output is in `verify_exact_output.txt`.

## 1. The conjecture

Source: Q. Chen, J.-M. Guo, W.-J. Li and Z. Wang, "A conjecture on the Nordhaus-Gaddum product type inequality for Laplacian eigenvalues of a graph", Electron. J. Combin. 32(4) (2025), #P4.37, [doi:10.37236/14060](https://doi.org/10.37236/14060), <https://www.combinatorics.org/ojs/index.php/eljc/article/view/v32i4p37>.

For a graph $G$ on $n$ vertices, write $\mu_ {1}(G) \ge \mu_ {2}(G) \ge \dots \ge \mu_ {n}(G) = 0$ for its Laplacian eigenvalues. Write $\overline{G}$ for the complement.

> Conjecture 20. For any graph $G$ with $n$ vertices and $k \le 3n/4$, we have $\mu_ {k}(G)\mu_ {k}(\overline{G}) \le n(n-k)$. Equality holds if and only if $G$ or $\overline{G}$ is isomorphic to the join of $K_ {k}$ and a disconnected graph on $n-k$ vertices with at least $k+1$ connected components.

What the source proves:

- Theorem 16 proves the case $k = 1$, which was a conjecture of Ashraf and Tayfeh-Rezaie.
- Theorem 18 proves the range $n/2 \le k \le 3n/4$.
- Proposition 19 shows that the bound fails for $3n/4 + 1 \le k \le n-2$ when $n \ge 12$. The witness is $K_ {1} \vee (K_ {\lceil (n-1)/2 \rceil} \cup K_ {\lfloor (n-1)/2 \rfloor})$.
- Remark 1 says the conjecture was checked by computer for all graphs with at most 9 vertices.
- Remark 2 notes that the conjecture would imply cases of the Li–Guo sum conjecture.

## 2. Status: false, first refuted by an anonymous preprint

The inequality is false. The first refutation is the following preprint. Its author is anonymous, and it has not been refereed.

> Anonymous, "Nordhaus–Gaddum products of Laplacian eigenvalues: a counterexample and the sharp limiting profile", version 0.1.0-candidate, 4 November 2026. Zenodo [doi:10.5281/zenodo.23942304](https://doi.org/10.5281/zenodo.23942304). Code: <https://github.com/ipitchford/nordhaus-gaddum-laplacian-products>. Release page: <https://evidencepress.org/releases/nordhaus-gaddum-laplacian-products/>.

On 2 December 2026, version 0.1.0-candidate was the only version on Zenodo and the head of the repository. It contains the following.

1. The 14-vertex Fano graph. It refutes the inequality at $n = 14$ and $k = 6$, where the product is $63 + 7\sqrt{57} > 112$.
2. The graphs $G(v,B,t)$ of Section 4 below, together with an exact product formula when $B$ is the incidence matrix of a symmetric design.
3. A family from the binary designs on $2^m - 1$ points, for $m \ge 3$. It fails at $k = 2^m - 2$ for every $n$ with $2^{m+1} - 2 \le n \le 2^{2m-2} + 1$. For example, it fails at $k = 6$ for $n = 14, \dots, 17$ and at $k = 14$ for $n = 30, \dots, 65$.
4. A construction that needs no design, analysed by a Rayleigh-quotient lower bound. It fails at every pair with $2(k+1) \le n < \lfloor (k+1)^2/4 \rfloor$. This range is non-empty exactly when $k \ge 8$.
5. The asymptotic profile of the largest product $M(n,k)$. As $k/n \to \theta$, the ratio $M(n,k)/n^2$ tends to $(1-\theta/2)^2$ when $\theta < 1/2$. It tends to $1/4$ when $\theta > 1/2$.
6. Bounds at $n = 2k+1$, which give no failure there, and structural results on near-extremal graphs.
7. A floating-point check of all graphs with $n \le 10$, which found no violation above $10^{-9}$.

The preprint lists as undecided the case $n = 2k+1$ for $k \ge 5$. It also leaves undecided most $k$ below about $2\sqrt{n}$, apart from the design family, and some other pairs.

The preprint has nothing at $k = 7$. There is no non-trivial symmetric design on 8 points, and its design-free range is empty for $k = 7$. Outside its design formula, it has no failure at or beyond $n = \lfloor (k+1)^2/4 \rfloor$. It has nothing on threshold graphs or complete multipartite graphs, and no computation at $n = 11$.

Earlier, S. Gibson (arXiv:2609.16049, 12 September 2026) refuted only the equality clause, at $k = 3n/4$, using $K_ {2m,2m}$ and further families. Gibson's examples do not contradict the inequality.

## 3. What this note adds

These items are absent from the preprint and survived an independent referee check.

1. Failure at $k = 7$, at $n = 16$ and $n = 17$ (Section 5). As a result, the inequality fails for every $k \ge 6$. The Fano graph and Corollary 2 alone already give this.
2. Theorem 1 (Section 4). It gives the exact value of $\mu_ {k}(G)\mu_ {k}(\overline{G})$ for the preprint's graphs $G(v,B,t)$ with an arbitrary regular 0/1 matrix $B$. The preprint has the exact value only for symmetric designs; for general regular $B$ it has a lower bound.
3. Corollary 2 (Section 6). The inequality fails at $n = \lfloor (k+1)^2/4 \rfloor$ for every $k \ge 7$, which is exactly where the preprint's design-free bound gives equality. The note also gives new failing pairs beyond this boundary for $k = 8, 9, 11, 12, 13$. All of these pairs are certified exactly in Tables 1 to 3.
4. Theorem 3 (Section 7). The inequality holds for every threshold graph.
5. Proposition 4 (Section 8). The inequality holds for every complete multipartite graph.

## 4. The exact product formula

Two standard facts are used throughout.

- (F1) Since $L(G) + L(\overline{G}) = nI - J$, we have $\mu_ {j}(\overline{G}) = n - \mu_ {n-j}(G)$ for $1 \le j \le n-1$.
- (F2) Suppose $n/2 \le k \le 3n/4$. Then $\mu_ {k}(G) \le \mu_ {n-k}(G)$, so (F1) gives $\mu_ {k}(G) + \mu_ {k}(\overline{G}) \le n$. Hence the product is at most $n^2/4 \le n(n-k)$. This is Theorem 18 of the source, and it means only $k < n/2$ needs work.

Setup. Let $v \ge 2$ and $t \ge 0$. Let $B$ be a $v \times v$ matrix with entries 0 and 1 whose row sums and column sums all equal $r$.

Let $W$ be the orthogonal complement of the all-ones vector $\mathbf{1}$ in $\mathbb{R}^{v}$. Since $B\mathbf{1} = B^{T}\mathbf{1} = r\mathbf{1}$, both $B$ and $B^{T}$ map $W$ into itself. Let $\sigma_ {1} \ge \dots \ge \sigma_ {v-1} \ge 0$ be the singular values of $B$ restricted to $W$, and put $s = \sigma_ {v-1}$.

The graph $G = G(v,B,t)$ is the construction of Sections 3 and 5 of the preprint. Its vertex set is $C \cup I \cup T$, where $C = \lbrace c_ {1}, \dots, c_ {v} \rbrace$, $I = \lbrace y_ {1}, \dots, y_ {v} \rbrace$ and $\vert T \vert = t$. The edges are as follows:

- $C \cup T$ is a clique and $I$ is an independent set;
- $c_ {i}$ is adjacent to $y_ {j}$ exactly when $B_ {ij} = 1$;
- there are no edges between $I$ and $T$.

Thus $n = 2v + t$. Put $h = n - v = v + t$.

Theorem 1. Let $k = v - 1$ and $\delta = \bigl(\sqrt{h^2 + 4s^2} - h\bigr)/2$. Then

$$\mu_ {k}(G) = h + r + \delta, \qquad \mu_ {k}(\overline{G}) = n - r + \delta,$$

$$\mu_ {k}(G)\,\mu_ {k}(\overline{G}) = n(n-k-1) + r(v-r) + s^2 + n\delta .$$

So the excess over the conjectured bound is $\Delta = r(v-r) + s^2 + n\delta - n$.

Proof. The vertices of $C$ have degree $h + r - 1$. Those of $I$ have degree $r$, and those of $T$ have degree $h - 1$. In the block order $(C, I, T)$ the Laplacian is

$$L = \begin{pmatrix} (h+r)I - J & -B & -J \cr -B^{T} & rI & 0 \cr -J & 0 & hI - J \end{pmatrix}.$$

Take singular vectors of $B$ restricted to $W$. These are orthonormal bases $(u_ {i})$ and $(w_ {i})$ of $W$ with $Bw_ {i} = \sigma_ {i}u_ {i}$ and $B^{T}u_ {i} = \sigma_ {i}w_ {i}$. The spectrum of $L$ splits over three families of mutually orthogonal invariant subspaces, which together span $\mathbb{R}^{n}$.

1. For each $i$, the plane spanned by $(u_ {i}, 0, 0)$ and $(0, w_ {i}, 0)$ is invariant, because $J$ kills $W$. On it $L$ acts as the matrix with rows $(h+r, -\sigma_ {i})$ and $(-\sigma_ {i}, r)$. Its eigenvalues are $a_ {\pm}(\sigma_ {i}) = \bigl(h + 2r \pm \sqrt{h^2 + 4\sigma_ {i}^2}\bigr)/2$. This gives $2(v-1)$ eigenvalues.
2. The vectors $(0, 0, z)$ with $z \perp \mathbf{1}$ are eigenvectors with eigenvalue $h$. This gives $t - 1$ eigenvalues when $t \ge 1$.
3. The vectors that are constant on each cell form an invariant subspace. For $t \ge 1$ the quotient matrix has rows $(r+t, -r, -t)$, $(-r, r, 0)$ and $(-v, 0, v)$. Its eigenvalues are $0$ and the two roots $\rho_ {\pm}$ of $x^2 - (h+2r)x + rn$. For $t = 0$ the eigenvalues are $0$ and $2r$.

Location. The discriminant of the quadratic is $h^2 - 4r(v-r)$, which lies in $[0, h^2]$ because $h \ge v \ge 2\sqrt{r(v-r)}$. Hence $\rho_ {\pm} \in [r, h+r]$. Since $r \le v \le h$, both $h$ and $2r$ also lie in $[r, h+r]$. On the other hand, $a_ {+}(\sigma) \ge h + r$ and $a_ {-}(\sigma) \le r$ for every $\sigma \ge 0$. Moreover $a_ {+}$ increases with $\sigma$ and $a_ {-}$ decreases.

Ordering the spectrum therefore gives the following.

- The $v - 1$ largest eigenvalues are the $a_ {+}(\sigma_ {i})$. Hence $\mu_ {v-1}(G) = a_ {+}(s) = h + r + \delta$.
- The $v$ smallest eigenvalues are $0$ and the $a_ {-}(\sigma_ {i})$, which are non-negative because $L$ is positive semidefinite. Hence $\mu_ {n-v+1}(G) = a_ {-}(s) = r - \delta$.

By (F1), $\mu_ {v-1}(\overline{G}) = n - (r - \delta)$. Finally, $\delta^2 + h\delta = s^2$, so

$$(h + r + \delta)(n - r + \delta) = (h+r)(n-r) + n\delta + s^2 = n(n-v) + r(v-r) + s^2 + n\delta. \qquad \square$$

Remark (relation to the preprint). Suppose $B$ is the incidence matrix of a symmetric design with parameters $(v, r, \lambda)$. Then every $\sigma_ {i}^2$ equals $r - \lambda$, and $r(v-r) = (v-1)(r-\lambda)$. In that case Theorem 1 reduces to the preprint's formula (6), namely $n(n-v) + v(r-\lambda) + n\delta$. For a general regular $B$, the preprint's Section 5 gives the lower bound $n(n-v) + r(v-r)$. Theorem 1 adds the exact correction $s^2 + n\delta$.

Corollary 1 (monotonicity). Fix $B$. Then $\Delta$ is strictly decreasing in $n \ge 2v$. So the values of $n$ at which $G(v,B,n-2v)$ fails form an initial segment $2v, \dots, N$, which may be empty.

Proof. Treat $n$ as a real variable and put $D = \sqrt{h^2 + 4s^2}$. Then $\delta' = -\delta/D$ and

$$\Delta'(n) = \delta\Bigl(1 - \frac{n}{D}\Bigr) - 1 \le -1 .$$

The inequality uses $D \le n$, which is equivalent to $4s^2 \le v(2n - v)$. This holds because $\sum_ {i} \sigma_ {i}^2 = \Vert B \Vert_ {F}^2 - r^2 = r(v-r)$, so $s^2 \le r(v-r)/(v-1) \le v^2/4$, while $v(2n-v) \ge 3v^2$. $\square$

## 5. Failure at k = 7, and the table of certified pairs

Take $v = 8$. Let $B$ be the circulant with connection set $\lbrace 0, 1, 3 \rbrace$ and $r = 3$. So $c_ {i}$ is adjacent to $y_ {j}$ exactly when $j - i \in \lbrace 0, 1, 3 \rbrace \pmod 8$. The matrix $B^{T}B$ restricted to $W$ has eigenvalues $1$ (three times) and $3$ (four times), so $s^2 = 1$.

For $n = 16$ (that is, $t = 0$) the exact characteristic polynomials are

$$\det(xI - L(G)) = x(x-6)(x^2 - 14x + 32)^3(x^2 - 14x + 30)^4,$$

$$\det(xI - L(\overline{G})) = x(x-10)(x^2 - 18x + 64)^3(x^2 - 18x + 62)^4.$$

So $\mu_ {7}(G) = 7 + \sqrt{17}$ and $\mu_ {7}(\overline{G}) = 9 + \sqrt{17}$. The product is $80 + 16\sqrt{17}$, which exceeds $144 = 16 \cdot 9$ because $\sqrt{17} > 4$.

For $n = 17$, add one vertex joined to all of $C$. Then $\mu_ {7}(G) = (15 + \sqrt{85})/2$ and $\mu_ {7}(\overline{G}) = (19 + \sqrt{85})/2$. The product is $(185 + 17\sqrt{85})/2$, which exceeds $170$ because $17^2 \cdot 85 = 24565 > 24025 = 155^2$.

Theorem 2. For every $k \ge 6$ there are $n > 2k$ and a graph on $n$ vertices with $\mu_ {k}(G)\mu_ {k}(\overline{G}) > n(n-k)$.

Proof. For $k = 6$, use the Fano graph of the preprint. For $k \ge 7$, use Corollary 2 below; for $k = 7$, the graph above also works. $\square$

Table 1 lists every failing $n$ for one circulant $B$ per rank. All entries were certified from exact integer characteristic polynomials (section B of `verify_exact.py`). The last column gives the pairs that the preprint does not reach, either through its design-free range or through its design formula.

| $k$ | connection set mod $v$ | $r$ | $s^2$ | failing $n$ | preprint covers | new |
|---|---|---|---|---|---|---|
| 7 | 0, 1, 3 (mod 8) | 3 | $1$ | 16–17 | none | 16, 17 |
| 8 | 0, 1, 2, 4 (mod 9) | 4 | $1$ | 18–22 | 18–19 | 20–22 |
| 9 | 0, 1, 2, 3, 6 (mod 10) | 5 | $1$ | 20–27 | 20–24 | 25–27 |
| 11 | 0, 1, 2, 3, 5, 9 (mod 12) | 6 | $1$ | 24–38 | 24–35 | 36–38 |
| 12 | 0, 1, 2, 3, 6, 10 (mod 13) | 6 | $(7-\sqrt{13})/2$ | 26–46 | 26–43 | 44–46 |
| 13 | 0, 1, 2, 3, 5, 9 (mod 14) | 6 | $3 - 2\cos(2\pi/7)$ | 28–52 | 28–48 | 49–52 |

Notes on Table 1:

- At $k = 12$, the preprint reaches $n \le 43$ through its design formula applied to the projective plane of order 3. There is no non-trivial symmetric design on 8, 9, 10, 12 or 14 points, because $(v-1)$ never divides $r(r-1)$ for $2 \le r \le v-2$.
- In each row, the inequality holds again at the first $n$ after the listed range.
- Over all regular $B$ (exact enumeration with nauty `genbg` and certified $s^2$), the largest failing $n$ in the whole family $G(v,B,t)$ is 17, 17, 22 and 27 for $k = 6, 7, 8, 9$. So the ranges in Table 1 are the best this family can do at $k = 7, 8, 9$. The family never fails for $k \le 5$.

Table 2 gives exact closed forms at the new pairs. The general formula is $P = n(n-v) + r(v-r) + s^2 + \tfrac{n}{2}\bigl(\sqrt{h^2 + 4s^2} - h\bigr)$ with $h = n - v$. In each case `verify_exact.py` checks two things. First, the minimal polynomial of the closed form divides the characteristic polynomial. Second, a rigorous enclosure of the closed form meets only the isolating ball of the k-th largest root. Write $c = \cos(2\pi/7)$.

| $(n, k)$ | $\mu_ {k}(G)\,\mu_ {k}(\overline{G})$ | $n(n-k)$ | excess |
|---|---|---|---|
| (16, 7) | $80 + 16\sqrt{17}$ | 144 | 1.96969 |
| (17, 7) | $(185 + 17\sqrt{85})/2$ | 170 | 0.86613 |
| (20, 8) | $131 + 50\sqrt{5}$ | 240 | 2.80340 |
| (21, 8) | $147 + 21\sqrt{37}$ | 273 | 1.73801 |
| (22, 8) | $164 + 11\sqrt{173}$ | 308 | 0.68241 |
| (25, 9) | $(427 + 25\sqrt{229})/2$ | 400 | 2.65932 |
| (26, 9) | $234 + 26\sqrt{65}$ | 442 | 1.61870 |
| (27, 9) | $(511 + 27\sqrt{293})/2$ | 486 | 0.58278 |
| (36, 11) | $469 + 36\sqrt{145}$ | 900 | 2.49740 |
| (37, 11) | $(999 + 37\sqrt{629})/2$ | 962 | 1.47764 |
| (38, 11) | $531 + 38\sqrt{170}$ | 1026 | 0.45938 |
| (44, 12) | $(1455 - \sqrt{13})/2 + 22\sqrt{975 - 2\sqrt{13}}$ | 1408 | 2.10195 |
| (45, 12) | $(1531 - \sqrt{13})/2 + \tfrac{45}{2}\sqrt{1038 - 2\sqrt{13}}$ | 1485 | 1.08000 |
| (46, 12) | $(1609 - \sqrt{13})/2 + 23\sqrt{1103 - 2\sqrt{13}}$ | 1564 | 0.05938 |
| (49, 13) | $1817/2 - 2c + \tfrac{49}{2}\sqrt{1237 - 8c}$ | 1764 | 3.20375 |
| (50, 13) | $951 - 2c + 50\sqrt{327 - 2c}$ | 1850 | 2.18449 |
| (51, 13) | $1989/2 - 2c + \tfrac{51}{2}\sqrt{1381 - 8c}$ | 1938 | 1.16626 |
| (52, 13) | $1039 - 2c + 52\sqrt{364 - 2c}$ | 2028 | 0.14899 |

For the quadratic surds, the inequality also follows by squaring. For example, $164 + 11\sqrt{173} > 308$ because $121 \cdot 173 = 20933 > 20736 = 144^2$. For the last seven rows, positivity is certified by interval arithmetic with error below $10^{-60}$.

## 6. The boundary n = ⌊(k+1)²/4⌋

Corollary 2. Let $k \ge 7$, $v = k + 1$, $r = \lfloor v/2 \rfloor$ and $n = \lfloor v^2/4 \rfloor$. Let $B$ be any non-singular $r$-regular $v \times v$ matrix with entries 0 and 1. Then $G(v, B, n - 2v)$ satisfies

$$\mu_ {k}(G)\,\mu_ {k}(\overline{G}) = n(n-k) + s^2 + n\delta > n(n-k).$$

By the Lemma below, such a $B$ exists for every $v \ge 8$. Hence the inequality fails at $(n, k) = (\lfloor (k+1)^2/4 \rfloor, k)$ for every $k \ge 7$.

Proof. Because $v \ge 8$, we have $n = \lfloor v^2/4 \rfloor \ge 2v$, so $t = n - 2v \ge 0$. Also $r(v - r) = \lfloor v^2/4 \rfloor = n$, so Theorem 1 gives excess $\Delta = s^2 + n\delta$. Since $B\mathbf{1} = r\mathbf{1}$ with $r > 0$, $B$ is non-singular exactly when its restriction to $W$ is, that is, when $s > 0$. In that case $\delta > 0$. $\square$

For a set $S$ of residues mod $v$, let $B_ {S}$ be the circulant with $(B_ {S})_ {ij} = 1$ exactly when $j - i \in S$. Its eigenvalues are $f_ {S}(\zeta) = \sum_ {a \in S} \zeta^{a}$, where $\zeta$ runs over the v-th roots of unity. The value at $\zeta = 1$ is $r$.

Lemma. Let $v \ge 8$ and $r = \lfloor v/2 \rfloor$. Define $S = \lbrace 0, 1, \dots, r-1 \rbrace$ if $v$ is odd, and $S = \lbrace 0, 1, \dots, r-4 \rbrace \cup \lbrace r-1, r, r+2 \rbrace$ if $v$ is even. Then $S$ has $r$ elements and $B_ {S}$ is non-singular.

Proof. Let $\zeta^{v} = 1$ with $\zeta \ne 1$.

Odd $v$. Here $f_ {S}(\zeta) = (\zeta^{r} - 1)/(\zeta - 1)$. This vanishes only if $\zeta^{r} = 1$. But $\gcd(r, v) = \gcd(r, 2r+1) = 1$, which would force $\zeta = 1$.

Even $v = 2r$. Here $\varepsilon = \zeta^{r} \in \lbrace 1, -1 \rbrace$. Direct expansion gives

$$\zeta^{3}(\zeta - 1) f_ {S}(\zeta) = \varepsilon - \zeta^{3} + \varepsilon(\zeta - 1)(\zeta^{2} + \zeta^{3} + \zeta^{5}).$$

This equals $(\zeta - 1)^2 q(\zeta)$ when $\varepsilon = 1$, and $-p(\zeta)$ when $\varepsilon = -1$, where

$$q(x) = x^4 + x^3 + 2x^2 + 2x + 1, \qquad p(x) = x^6 - x^5 + x^4 + x^3 - x^2 + 1 .$$

Let $f$ be a real polynomial with a root $z$ satisfying $\vert z \vert = 1$. Then $f(1/z) = f(\bar z) = 0$. So $z$ is also a root of the reciprocal polynomial $f^{\ast}(x) = x^{\deg f} f(1/x)$, and hence of $f - f^{\ast}$. Here $q - q^{\ast} = -x(x-1)(x+1)$ and $p - p^{\ast} = -x(x-1)^3(x+1)$. So any root on the unit circle would be $\pm 1$. But $q(1) = 7$, $q(-1) = 1$ and $p(\pm 1) = 2$. Hence $f_ {S}(\zeta) \ne 0$. $\square$

An earlier draft of this note split even $v$ by residue mod 8 and 24, and checked the class $v \equiv 12 \pmod{24}$ only by computer, up to $v = 1000$. The single even pattern above removes that gap. `verify_exact.py` also checks $\det B_ {S} \ne 0$ exactly for every $8 \le v \le 400$.

Table 3 gives the certified excess $\mu_ {k}(G)\mu_ {k}(\overline{G}) - n(n-k)$ at the boundary for $v = 8, \dots, 30$, using these circulants (section C of `verify_exact.py`). At some ranks the preprint's design formula already gives failure at the boundary. These ranks are marked "design", and the symmetric design used is given. Of the 23 ranks in the table, 15 are new.

| $k$ | $n$ | $s^2$ | excess | note |
|---|---|---|---|---|
| 7 | 16 | 0.585786 | 1.746828 | |
| 8 | 20 | 0.283119 | 0.796681 | |
| 9 | 25 | 0.145898 | 0.388904 | |
| 10 | 30 | 0.271554 | 0.700002 | design (11, 5, 2) |
| 11 | 36 | 1 | 2.497405 | |
| 12 | 42 | 0.265188 | 0.649132 | design (13, 4, 1) |
| 13 | 49 | 1 | 2.398859 | |
| 14 | 56 | 0.261295 | 0.618130 | design (15, 7, 3) |
| 15 | 64 | 0.621507 | 1.449960 | design (16, 6, 2) |
| 16 | 72 | 0.258736 | 0.597416 | |
| 17 | 81 | 1 | 2.285391 | |
| 18 | 90 | 0.256961 | 0.582671 | design (19, 9, 4) |
| 19 | 100 | 0.621051 | 1.397290 | |
| 20 | 110 | 0.255680 | 0.571678 | |
| 21 | 121 | 0.816997 | 1.815465 | |
| 22 | 132 | 0.254723 | 0.563188 | design (23, 11, 5) |
| 23 | 144 | 0.585786 | 1.288702 | |
| 24 | 156 | 0.253990 | 0.556446 | design (25, 9, 3) |
| 25 | 169 | 0.352150 | 0.768321 | |
| 26 | 182 | 0.253415 | 0.550971 | design (27, 13, 6) |
| 27 | 196 | 0.188304 | 0.407991 | |
| 28 | 210 | 0.252957 | 0.546441 | |
| 29 | 225 | 0.145898 | 0.314241 | |

In general the preprint's design formula reaches the boundary whenever a symmetric design on $k+1$ points has $r - \lambda$ large enough. This includes every Hadamard design with $k + 1 = 4m - 1 \ge 11$ and every Menon design with $k + 1 = 4u^2$. At $k = 20$, the projective plane of order 4 is too weak, and $(22, 7, 2)$ and $(29, 8, 2)$ would be too weak even if they existed. Corollary 2 needs no design at all.

## 7. Threshold graphs

A threshold graph is a graph that can be reduced to a single vertex by repeatedly deleting an isolated vertex or a dominating vertex. Equivalently, it can be built by repeatedly adding such a vertex. The complement of a threshold graph is again threshold.

Merris's theorem (R. Merris, "Degree maximal graphs are Laplacian integral", Linear Algebra Appl. 199 (1994) 381–389, [doi:10.1016/0024-3795(94)90361-1](https://doi.org/10.1016/0024-3795(94)90361-1)). For a threshold graph $G$, the Laplacian spectrum, as a partition, is the conjugate of the degree sequence. In other words, $\mu_ {i}(G) = d^{\ast}_ {i} = \vert \lbrace u : d(u) \ge i \rbrace \vert$ for $1 \le i \le n$.

Theorem 3. For every threshold graph $G$ on $n$ vertices and every $1 \le k \le 3n/4$, we have $\mu_ {k}(G)\,\mu_ {k}(\overline{G}) \le n(n-k)$.

Proof. By (F2) we may assume $k < n/2$, so $n \ge 2k + 1$. Put $p = \vert \lbrace u : d(u) \ge n-k \rbrace \vert$ and $q = \vert \lbrace u : d(u) \le k-1 \rbrace \vert$.

By Merris's theorem, $\mu_ {k}(G) = n - q$. The complement is threshold with degrees $n - 1 - d(u)$, so $\mu_ {k}(\overline{G}) = \vert \lbrace u : d(u) \le n-1-k \rbrace \vert = n - p$. Now

$$n(n-k) - (n-p)(n-q) = n(p + q - k) - pq .$$

If $p \ge k$, this equals $n(p-k) + q(n-p) \ge 0$. The case $q \ge k$ is symmetric. So it suffices to show that $p \ge k$ or $q \ge k$.

Fix a deletion order $w_ {1}, \dots, w_ {n}$. Here $w_ {j}$ is isolated (type I) or dominating (type D) in $G - \lbrace w_ {1}, \dots, w_ {j-1} \rbrace$. For $j \le n-1$ exactly one type applies, since that graph has at least two vertices.

For $i < j$, the pair $w_ {i}w_ {j}$ is an edge exactly when $w_ {i}$ has type D. Let $D_ {j}$ and $I_ {j}$ count the vertices of type D and type I among $w_ {1}, \dots, w_ {j-1}$, so $D_ {j} + I_ {j} = j - 1$. Then

- if $w_ {j}$ has type D, $d(w_ {j}) = D_ {j} + (n - j) = n - 1 - I_ {j}$, so it counts towards $p$ exactly when $I_ {j} \le k-1$;
- if $w_ {j}$ has type I, $d(w_ {j}) = D_ {j}$, so it counts towards $q$ exactly when $D_ {j} \le k-1$.

Look at $w_ {1}, \dots, w_ {2k-1}$, which come before $w_ {n-1}$. Suppose at most $k - 1$ of them have type I. Then each of the at least $k$ vertices of type D among them has $I_ {j} \le k - 1$, so $p \ge k$. Otherwise at most $k - 1$ of them have type D. Then each of the at least $k$ vertices of type I among them has $D_ {j} \le k - 1$, so $q \ge k$. $\square$

`verify_exact.py` checks all $16383$ threshold graphs with $n \le 14$ exactly. For each one it confirms Merris's theorem , namely that the characteristic polynomial equals $`\prod_{i}(x - d^{\ast}_{i})`$, and the inequality for every $k \le 3n/4$.

## 8. Complete multipartite graphs

Proposition 4. Let $G = K_ {n_ {1}, \dots, n_ {m}}$ with $n_ {1} \ge \dots \ge n_ {m} \ge 1$ and $m \ge 1$. Then $\mu_ {k}(G)\,\mu_ {k}(\overline{G}) \le n(n-k)$ for every $1 \le k \le 3n/4$.

Proof. By (F2) we may assume $k < n/2$. The complement $\overline{G}$ is the disjoint union of the cliques $K_ {n_ {i}}$. Its spectrum is $n_ {i}$ with multiplicity $n_ {i} - 1$ for each $i$, together with $m$ zeros. So $\mu_ {k}(\overline{G}) \le n_ {1}$.

If $n_ {1} \le n - k$, the product is at most $n \cdot n_ {1} \le n(n-k)$.

Otherwise $n_ {1} > n - k > n/2$, so every other part is smaller than $n_ {1}$. By (F1) the spectrum of $G$ consists of $0$ and of $n$ with multiplicity $m - 1$. The remaining eigenvalues are $n - n_ {i}$, each with multiplicity $n_ {i} - 1$. The eigenvalues larger than $n - n_ {1}$ number at most $(m-1) + \sum_ {i \ge 2}(n_ {i} - 1) = n - n_ {1} \le k - 1$. Hence $\mu_ {k}(G) \le n - n_ {1}$. The product is then at most $n_ {1}(n - n_ {1}) \le n^2/4 < n(n-k)$. $\square$

An earlier draft of this note wrote the last bound as $n(k-1) < n(n-k)$, which is valid only for $k < n/2$. That restriction is harmless because of (F2).

Threshold graphs and complete multipartite graphs are both cographs. `verify_exact.py` also builds every Laplacian spectrum of a cograph on $n \le 13$ vertices exactly. It uses the rules that a disjoint union takes the union of the spectra, and that the complement replaces $\mu$ by $n - \mu$ away from one zero. No spectrum violates the inequality. A separate run of the same recursion up to $n = 14$ covered 507297 spectra in total and also found no violation. Whether the inequality holds for all cographs is open.

## 9. What remains open

- Ranks $k = 2, 3, 4, 5$. No counterexample is known, and the family $G(v,B,t)$ never fails there. The case $k = 2$ is at least as hard as the Grijó et al. conjecture $\mu_ {n-2}(G) + \mu_ {n-2}(\overline{G}) \ge 2$ (Remark 2 of the source; see arXiv:2611.40927, Section 5).
- The odd central case $n = 2k+1$, for every $k \ge 2$. A double-precision computation found no violation for $n \le 11$.
- For each $k \ge 6$, the orders $n$ beyond the ranges found here. For example, at $k = 6$ the open orders are $n = 13$ and $n \ge 18$. At $k = 7$ they are $n = 15$ and $n \ge 18$. It is also open whether the set of failing $n$ is finite for fixed $k$.
- The smallest counterexample. It has 12, 13 or 14 vertices, provided one accepts the double-precision check of all graphs with $n \le 11$ described in Section 10.
- Whether the inequality holds for all cographs.

## 10. Computational evidence in double precision (not re-run by the independent check)

- All 1,018,997,864 graphs on 11 vertices were checked, covered as the 509,498,932 graphs with at most 27 edges together with their complements. For every $k \le 5$ there was no violation. Products within $10^{-6}$ of $n(n-k)$ were certified exactly. In each such case $G$ or $\overline{G}$ has at least $k+1$ components, and this forces the product to be at most $n(n-k)$. Among the remaining graphs, the largest products fall short of $n(n-k)$ by 1.24, 2.84, 3.93 and 6.00 for $k = 2, 3, 4, 5$. The method is Householder plus QL in double precision with a $10^{-6}$ margin, so this is not a proof.
- All split graphs on 12 and 13 vertices were checked, with no violation. On 14 vertices the only violations are the Fano graph and its complement, at $k = 6$.
- Simulated annealing found no violation at the pairs (n, k) = (12, 3–5), (13, 3–6), (14, 5), (16, 5), (15, 7), (17, 8), (18, 6) and (18, 7). This is heuristic only.

## 11. Reproduce

`verify_exact.py` needs Python 3 with `python-flint` (version 0.6 or later) and `sympy` (version 1.12 or later). Install them with `pip install python-flint sympy`, then run

```
python3 verify_exact.py > verify_exact_output.txt
```

It takes about two minutes on one core. The program exits with an error if any check fails. It covers the following:

- A: the Fano graph;
- B: every $n$ of Table 1, with agreement with Theorem 1;
- B2: the closed forms of Table 2;
- C: Corollary 2 for $v = 8, \dots, 30$, the unit-circle certificate, and $\det B_ {S} \ne 0$ for $v \le 400$;
- D: Theorem 3 for $n \le 14$;
- E: Proposition 4 for $n \le 12$;
- F: Theorem 1 on 400 random instances;
- G: all cograph spectra for $n \le 13$.

## 12. Prior work

- Q. Chen, J.-M. Guo, W.-J. Li, Z. Wang, Electron. J. Combin. 32(4) (2025) #P4.37, [doi:10.37236/14060](https://doi.org/10.37236/14060). This is the source of the conjecture; it proves $k = 1$ and $n/2 \le k \le 3n/4$.
- F. Ashraf, B. Tayfeh-Rezaie, Electron. J. Combin. 21(3) (2014) #P3.6. This is where the $k = 1$ conjecture comes from.
- W.-J. Li, J.-M. Guo, Electron. J. Combin. 31(1) (2024) #P1.31, [doi:10.37236/12008](https://doi.org/10.37236/12008). This is the sum version.
- R. Grijó, L. S. de Lima, C. S. Oliveira, G. Porto, V. Trevisan, Discrete Appl. Math. 267 (2019) 176–183. This contains the conjecture $\mu_ {2}(G) + \mu_ {2}(\overline{G}) \le 2n - 2$.
- S. Gibson, arXiv:2609.16049 (2026). It refutes the equality clause at $k = 3n/4$.
- Anonymous, Zenodo [doi:10.5281/zenodo.23942304](https://doi.org/10.5281/zenodo.23942304) (4 November 2026). This is the first refutation of the inequality; Section 2 lists its contents.
- Q. Chen, J.-M. Guo, Z. Wang, arXiv:2611.40927 (30 November 2026). It cites the anonymous preprint and uses its binary-design graphs (its Lemma 32 and Corollary 4) for a sum problem. It does not discuss the status of Conjecture 20.
- R. Merris, Linear Algebra Appl. 199 (1994) 381–389. This is the source of the Laplacian spectrum of threshold graphs.

## 13. Status

- This note has not been peer reviewed. It was prepared with assistance from Claude (Anthropic). A separate Claude pass refereed it, re-derived the proofs and wrote `verify_exact.py`.
- The following are proved in full in this note: Theorem 1, Corollary 1, Corollary 2 with its Lemma, Theorem 2 (with the Fano graph from the preprint), Theorem 3 and Proposition 4.
- The following are exact or certified computations: Tables 1–3, the closed forms in Table 2, the threshold, multipartite and cograph checks, and the enumeration of the family $G(v,B,t)$ for $v \le 10$ (these last runs used nauty `genbg` and are not part of `verify_exact.py`). Here "certified" means integer characteristic polynomials with root enclosures checked by Arb.
- The following are double precision only: the check of all graphs with $n = 11$, the split-graph search and the annealing runs in Section 10.
- Credit: the counterexample, the graph family $G(v,B,t)$, the design formula and the design-free range are due to the anonymous preprint.
