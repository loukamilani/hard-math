# The double-comet spectral-gap conjecture for trees of order 52 to 199

This note is about a conjecture of Jovović, Koledin and Stanić, as stated in Conjecture 1.1 of

> D. Cai, Z. Chen, X.-D. Zhang, *A finite threshold for the double-comet conjecture*, [arXiv:2610.02913](https://arxiv.org/abs/2610.02913) (v1, 2 Oct 2026). Below: "CCZ".

For integers $`k \ge 0`$ and $`\ell \ge 2`$, the balanced double comet $`C(k, \ell)`$ is a path on $`\ell`$ vertices with $`k`$ new leaves attached to each of its two ends. It has $`2k + \ell`$ vertices; the two ends of the path are its hubs.

For a tree $`T`$, write $`g(T) = \lambda_ {1}(T) - \lambda_ {2}(T)`$ for the difference between the two largest adjacency eigenvalues.

> **Conjecture (Jovović–Koledin–Stanić).** For every $`n \ge 2`$, the minimum of $`g(T)`$ over trees $`T`$ of order $`n`$ is attained by a balanced double comet.

## Summary

Before this note, the conjecture was known for $`n \le 20`$ (computer search, Jovović–Koledin–Stanić) and for $`n \ge 200`$ (CCZ, Theorem 1.2, which also shows that every minimiser is a balanced double comet).

**This note extends the CCZ theorem down to order 52**: their range $`n \ge 200`$ becomes $`n \ge 52`$. Together with an exhaustive computation for $`n \le 24`$, the conjecture now holds for $`n \le 24`$ and for $`n \ge 52`$. The range $`25 \le n \le 51`$ is still open.

- **Theorem A.** Let $`52 \le n \le 199`$. Every tree of order $`n`$ with minimum gap is a balanced double comet. It is unique up to isomorphism: it is $`C(k, n-2k)`$ with the value of $`k`$ listed for $`n`$ in `outputs/comet_table.txt`.
- **Theorem B (floating-point computation).** For $`n \le 24`$, every tree of order $`n`$ with minimum gap is a balanced double comet, and it is unique. The referee's exhaustive run covers $`n \le 23`$, and the original run covers $`n = 24`$.

The proof of Theorem A keeps the structure of the CCZ proof. CCZ's Section 7 is the only part that needs $`n \ge 200`$; it is replaced by a computation done separately for each $`n`$. Their Theorem 6.7 is re-proved with its constants turned into parameters that the computation checks.

- The proof uses the lemmas of CCZ, cited by number below.
- It adds three elementary lemmas about rooted trees (Lemmas J, M and R), proved in full below.
- It uses certified computations: exact integer Sturm counts for the comet gaps, and interval arithmetic for the inequalities.

The result was found by an AI-assisted search (see "Status") and then refereed. The referee re-ran all scripts and wrote independent code for every computational step. The independent code certifies exactly the same range $`52 \le n \le 199`$. Nothing here has been peer reviewed.

## Where CCZ use $`n \ge 200`$

The hypotheses below are quoted from CCZ. "Not used" means that this note does not need the item.

| Item in CCZ | Hypothesis as stated | Use here |
|---|---|---|
| Thm 2.1, Prop. 2.2 | "Let $`G`$ be a connected graph on at least two vertices" | not used |
| Prop. 2.3 | adds an automorphism exchanging $`u`$ and $`v`$ | not used |
| Thm 3.1 | "For every $`k \ge 3`$ and $`\ell \ge 2`$" | not used (exact comet gaps replace it) |
| Cor. 3.2 | "for every integer $`n \ge 35`$" | not used |
| Lemma 4.1, 4.2 | rooted tree $`(H,a)`$ with "$`r = \rho(H) > 2`$", $`w`$ a Perron maximum nearest to $`a`$ | used |
| Lemma 4.3 | "Let $`H`$ be a tree, let $`Q`$ be any nonempty path in $`H`$"; forest version | used |
| Lemma 4.4 | "Let $`H`$ be a nontrivial tree ... let $`w`$ be any vertex ... If $`r^2 > M \ge \Vert B\Vert^2`$" | used |
| Lemma 5.1, (5.1) | "Every tree $`H`$ with $`\rho(H) > 2`$" | used |
| Lemma 5.1, (5.2) | "if $`T`$ minimizes ... among trees of its order $`n \ge 35`$" | replaced by Step 0 |
| Lemmas 6.1, 6.2, 6.5 | section hypothesis: "$`T`$ is a tree with ... $`\beta = \lambda_ {2}(T) > 2`$" | used |
| Lemma 6.3 | "a tree of order $`h`$ with spectral radius $`r > 1`$" | used |
| Lemma 6.4 | "$`H`$ have spectral radius $`r > 2`$ ... any $`R \ge r`$" | used |
| Lemma 6.6 | "In the edge-center alternative ... Assume $`\beta > \max\{\mu_ {1}, \mu_ {2}\}`$, $`h_ {1}(\beta)h_ {2}(\beta) < 1`$" | used |
| Thm 6.7 | "Suppose $`T`$ minimizes ... If $`\beta > 4`$ and ... $`E \le 3`$" (its proof also uses Cor. 3.2) | rebuilt with parameters |
| Lemma 7.1 | "If $`n \ge 200`$, then $`\lambda_ {2}(T) > 4`$" | not used |
| Lemmas 7.2, 7.3 | "For every $`n \ge 200`$" | not used |

So $`n \ge 200`$ enters only through Section 7, which supplies the two hypotheses of Theorem 6.7. Two facts show why Section 7 cannot simply be pushed down:

- Below about $`n = 102`$ the best comet itself has $`\lambda_ {2} < 4`$. For example, at $`n = 100`$ the best $`k`$ is 14, so the hub degree is 15 and $`\lambda_ {2} < 4`$. So no sharper version of Lemma 7.1 can make Theorem 6.7 apply verbatim there.
- Feeding the exact comet gaps into Lemma 6.5 already gives $`\beta > 4`$ and $`E \le 3`$ for $`n \ge 173`$ (`outputs/feasible_paperonly.txt`). With Lemma M added this improves to $`n \ge 161`$. Getting below that needs Theorem 6.7 itself to be rebuilt.

## Notation

Notation follows CCZ. $`T`$ is a tree of order $`n`$ with $`R = \lambda_ {1}(T)`$, $`\beta = \lambda_ {2}(T)`$, $`g = R - \beta`$ and $`\eta = 2Rg`$. When $`R > 2`$, put

```math
q = \frac{R - \sqrt{R^2 - 4}}{2}, \qquad y = q^{-2}, \qquad\text{so that}\qquad R^2 = y + 2 + y^{-1}.
```

Write $`\Phi(m) = 2 + \sqrt{m^2 + 4}`$ (CCZ, Lemma 4.3). This function is increasing.

**Rooted trees (CCZ, Section 4.1).** Let $`(H, a)`$ be a rooted tree with $`r = \rho(H) > 2`$ and unit positive Perron vector $`p`$. Choose a vertex $`w`$ of maximum Perron coordinate that is nearest to $`a`$. CCZ put

```math
h = |V(H)|, \qquad D = \mathrm{dist}(a, w), \qquad N = \lfloor r^2 \rfloor, \qquad E = h - N - D \ge 0 .
```

We also use the following quantities:

- $`d = \deg_ {H}(w)`$ and $`j = N - d`$;
- $`s`$, the number of vertices at distance 2 from $`w`$;
- $`K`$, the ball of radius 2 about $`w`$, and $`Q`$, the path from $`a`$ to $`w`$;
- $`c`$, the number of vertices of $`H`$ in neither $`K`$ nor $`Q`$ (called $`q`$ in the proof of CCZ Lemma 4.2).

CCZ's identity (4.4) reads

```math
r^2 = d + \sum_{\mathrm{dist}(w,v) = 2} \frac{p_v}{p_w}.
```

**Spectral centres (CCZ, Section 6).** Lemma 6.1 gives two rooted components $`(H_ {1}, a_ {1})`$ and $`(H_ {2}, a_ {2})`$ of $`T`$. They are the two sides of a centre edge, or two branches of radius exactly $`\beta`$ at a centre vertex. In both cases $`\beta \le r_ {i} < R`$. Each $`H_ {i}`$ carries the quantities above with an index $`i`$. The total defect is $`E = E_ {1} + E_ {2} + z`$, where $`z`$ counts the vertices in unselected branches at a centre vertex. By (6.3), $`D_ {1} + D_ {2} + \chi = n - N_ {1} - N_ {2} - E`$.

## Lemma 0: the parts of CCZ (6.12)–(6.14) that hold for every rooted tree

CCZ derive the following bounds inside the proof of their Theorem 6.7. The derivations do not use $`\beta > 4`$ or $`E \le 3`$, so they hold for every rooted tree. We restate them with their proofs, because the rebuilt argument uses them with general parameters.

**Lemma 0.** Let $`(H, a)`$ be a rooted tree with $`r > 2`$, in the notation above.

1. $`\Vert A(H - w)\Vert^2 < \Phi(E + j)`$ and $`s \le E + j + 1`$.
2. Suppose $`j = 0`$ and $`N > \Phi(E)`$. Then $`0 \le r^2 - N < (E+1)/(N - \Phi(E))`$. Also, for every $`x`$ with $`\Phi(E) < x \le r^2`$,

   ```math
   p_w^2 \ge \Big(2 + \frac{2(E+1)}{(x - \Phi(E))^2}\Big)^{-1}.
   ```

*Proof.* (1) Suppose first $`D \ge 1`$. The forest $`H - w`$ has $`h - 1 - d`$ edges, and the path $`Q - w`$ has $`D - 1`$ of them. So $`H - w`$ has $`h - d - D = N + E - d = E + j`$ edges outside $`Q - w`$. The forest version of Lemma 4.3 gives $`\Vert A(H-w)\Vert^2 < \Phi(E+j)`$.

If $`D = 0`$, the forest $`H - w`$ has $`E + j - 1`$ edges, and (4.1) gives $`\Vert A(H-w)\Vert^2 \le E + j - 1 < \Phi(E + j)`$.

For $`s`$: each vertex $`v`$ at distance 2 from $`w`$ has a unique edge $`uv`$ with $`u`$ adjacent to $`w`$. These are distinct edges of $`H - w`$. At most one of them lies on $`Q - w`$, and the others are among the $`E + j`$ edges counted above (or the $`E + j - 1`$ edges when $`D = 0`$).

(2) If $`j = 0`$, part (1) gives $`\Vert A(H-w)\Vert^2 < \Phi(E)`$ and $`s \le E + 1`$. Apply Lemma 4.4 with $`M = \Phi(E)`$. This gives $`r^2 - N = r^2 - d \le s/(r^2 - \Phi(E))`$.

The inequality is strict. If $`s = 0`$, then $`r^2 = d`$ by (4.4). If $`s \ge 1`$, then in the proof of Lemma 4.4 the bound $`c_ {4} \le s\Vert B\Vert^2 < sM`$ is strict.

Now use $`r^2 \ge N`$. The mass bound is the second inequality of (4.8), with $`s \le E + 1`$ and $`r^2 - M \ge x - M`$. $`\square`$

## The new lemmas

All three lemmas are in the rooted-tree setting above, with $`r > 2`$.

### Lemma J (the hub-degree deficit)

```math
0 \le j < E + \frac{r}{r-1}, \qquad\text{and}\qquad j \le E \ \text{ if } D \le 1 .
```

*Proof.* Each ratio $`p_ {v}/p_ {w}`$ in (4.4) is at most 1, because $`w`$ is a maximum. If $`v`$ is a leaf with neighbour $`u`$, the Perron equation gives $`p_ {v} = p_ {u}/r \le p_ {w}/r`$.

By (4.4), $`d \le r^2`$. Since $`d`$ is an integer, $`d \le N`$, so $`j \ge 0`$. Also $`j = N - d \le r^2 - d`$, which is the sum in (4.4).

By the proof of CCZ Lemma 4.2, $`c \le E`$.

Let $`v`$ be a vertex at distance 2 from $`w`$ that is not a leaf and not on $`Q`$. Then $`v`$ has a neighbour at distance 3 from $`w`$. That neighbour is not in $`K`$. It is not on $`Q`$ either: otherwise the subpath of $`Q`$ from $`w`$ to it would pass through $`v`$. These neighbours are distinct for distinct $`v`$. So there are at most $`c`$ such vertices $`v`$; call their number $`m`$.

Case 1: $`D \ge 2`$. Here $`|K| = 1 + d + s`$ and $`|K \cup Q| = |K| + D - 2`$. So $`h = d + s + D - 1 + c`$, and with $`h = N + E + D`$ this gives $`s = j + E + 1 - c`$.

Exactly one vertex at distance 2 lies on $`Q`$. It is nearer to $`a`$ than $`w`$, so it is not a maximum, and its ratio is $`< 1`$. The other $`s - 1`$ vertices are $`m \le c`$ non-leaves (ratio $`\le 1`$) and $`s - 1 - m`$ leaves (ratio $`\le 1/r`$).

The bound $`1 + m + (s - 1 - m)/r`$ increases with $`m`$. So

```math
j < 1 + c + \frac{s - 1 - c}{r} = 1 + c + \frac{j + E - c}{r}.
```

(If $`s - 1 < c`$, then $`1 + m + (s-1-m)/r \le s \le 1 + c + (s-1-c)/r`$ still holds.) Hence

```math
j\Big(1 - \frac1r\Big) < 1 + c\Big(1 - \frac2r\Big) + \frac{E}{r} \le 1 + E\Big(1 - \frac1r\Big),
```

using $`c \le E`$ and $`r > 2`$. Dividing by $`1 - 1/r`$ gives $`j < E + r/(r-1)`$.

Case 2: $`D \le 1`$. Now $`Q \subseteq K`$ and $`h = 1 + d + s + c`$, so $`s = j + E + D - 1 - c`$. No vertex at distance 2 lies on $`Q`$. As before,

```math
j \le m + \frac{s - m}{r} \le c + \frac{s - c}{r}.
```

(If $`s < c`$, then $`m + (s-m)/r \le s \le c + (s-c)/r`$ still holds.) This gives

```math
j\Big(1 - \frac1r\Big) \le c\Big(1 - \frac2r\Big) + \frac{E + D - 1}{r} \le E\Big(1 - \frac1r\Big) + \frac{D - 1}{r} \le E\Big(1 - \frac1r\Big),
```

so $`j \le E`$. $`\square`$

### Lemma M (a Perron-mass bound without a hub-degree hypothesis)

Put

```math
J = \Big\lfloor E + \frac{r}{r-1} \Big\rfloor, \qquad M^{\ast} = \Phi(E + J), \qquad s^{\ast} = \min\Big(E + J + 1,\ \Big\lfloor (E+1)\frac{2r-1}{r-1} \Big\rfloor\Big).
```

If $`r^2 > M^{\ast}`$, then

```math
p_w^2 \ge \Big(2 + \frac{2 s^{\ast}}{(r^2 - M^{\ast})^2}\Big)^{-1}.
```

*Proof.* By Lemma J, $`j \le J`$. Since $`\Phi`$ is increasing, Lemma 0(1) gives $`\Vert A(H-w)\Vert^2 < \Phi(E + j) \le M^{\ast}`$ and $`s \le E + j + 1 \le E + J + 1`$. Lemma 4.2 gives $`s \le (E+1)(2r-1)/(r-1)`$, so $`s \le s^{\ast}`$. Now apply Lemma 4.4 with $`M = M^{\ast}`$. $`\square`$

The bound increases with $`r`$ and decreases with $`E`$. So it may be evaluated at any lower bound for $`r^2`$ and any upper bound for $`E`$.

### Lemma R (a resolvent bound for the hub-degree deficit)

If $`D \ge 1`$, let $`u_ {1}`$ be the neighbour of $`w`$ on $`Q`$, and let $`e_ {Q}`$ be the number of vertices of the branch of $`H - w`$ at $`u_ {1}`$ that are not on $`Q`$. If $`D = 0`$, put $`e_ {Q} = 0`$.

For every other neighbour $`u`$ of $`w`$, let $`t_ {u}`$ be the number of vertices of the branch at $`u`$ other than $`u`$. Put $`T' = \sum t_ {u}`$ and $`\sigma = (r - \sqrt{r^2 - 4})/2`$.

Counting vertices gives $`T' + e_ {Q} = E + j`$ when $`D \ge 1`$, and $`T' = E + j - 1`$ when $`D = 0`$.

**Lemma R.** Suppose $`T' < r^2`$, $`e_ {Q} \le r\sqrt{r^2 - 4}`$ and $`r - \sigma - e_ {Q}/r > 0`$. Then

```math
r^2 - d \le \frac{T'}{r^2 - T'} + \frac{r}{r - \sigma - e_Q/r} - 1 .
```

*Proof.* For a neighbour $`u`$ of $`w`$, let $`F_ {u}`$ be its branch. Write $`R_ {u}`$ for the diagonal entry at $`u`$ of $`(rI - A(F_ {u}))^{-1}`$; it exists because $`\rho(F_ {u}) < r`$.

The Perron equations give $`p_ {u} = p_ {w} R_ {u}`$, and $`r p_ {w} = \sum_ {u} p_ {u}`$. So $`\sum_ {u} R_ {u} = r`$, and therefore

```math
r^2 - d = \sum_{u \sim w} \big(r R_u - 1\big).
```

Branches not containing the path. The branch $`F_ {u}`$ has $`t_ {u} + 1`$ vertices, so $`\rho(F_ {u})^2 \le t_ {u}`$ by (4.1). Odd closed walks do not exist in a bipartite graph, so the diagonal entry is $`r`$ times the corresponding entry of $`(r^2 I - A^2)^{-1}`$. That entry is at most $`1/(r^2 - \rho^2)`$. Hence

```math
R_u \le \frac{r}{r^2 - t_u}, \qquad r R_u - 1 \le f(t_u), \qquad f(t) = \frac{t}{r^2 - t}.
```

The function $`f`$ is convex on $`[0, r^2)`$ with $`f(0) = 0`$. So it is superadditive, and these branches contribute at most $`f(T')`$.

The path branch, when $`D \ge 1`$. Write $`u_ {1}, \dots, u_ {D} = a`$ for the vertices of $`Q - w`$. Let $`k_ {i}`$ be the total size of the side subtrees hanging at $`u_ {i}`$ off $`Q`$, and $`K_ {i} = k_ {i} + \dots + k_ {D}`$; then $`K_ {1} = e_ {Q}`$.

Let $`\rho_ {i}`$ be the root resolvent at $`u_ {i}`$ of the subtree formed by $`u_ {i}, \dots, u_ {D}`$ and their side subtrees. With $`\rho_ {D+1} = 0`$, the standard continued-fraction recursion for trees is

```math
\rho_i = \frac{1}{\,r - \sum_{S \text{ at } u_i} R_S - \rho_{i+1}\,},
```

where every denominator is positive. A side subtree $`S`$ has $`|S| \le e_ {Q} < r^2`$ vertices. As above, $`R_ {S} \le r/(r^2 - |S| + 1) \le |S|/r`$; the last step is $`(|S| - 1)(r^2 - |S|) \ge 0`$.

We show $`\rho_ {i} \le 1/(r - \sigma - K_ {i}/r)`$ by downward induction on $`i`$. For $`i = D`$ this follows from $`\rho_ {D} \le 1/(r - K_ {D}/r)`$.

For the inductive step, put $`c' = \sigma + K_ {i+1}/r`$. Then $`\sigma \le c' \le \sigma + e_ {Q}/r \le \sigma + \sqrt{r^2-4} = 1/\sigma`$. The numbers $`\sigma`$ and $`1/\sigma`$ are the roots of $`x^2 - rx + 1`$, so $`c'(r - c') \ge 1`$, that is, $`1/(r - c') \le c'`$. By induction $`\rho_ {i+1} \le 1/(r - c') \le c'`$. Hence

```math
\sum_S R_S + \rho_{i+1} \le \frac{k_i}{r} + \sigma + \frac{K_{i+1}}{r} = \sigma + \frac{K_i}{r} < r ,
```

and $`\rho_ {i} \le 1/(r - \sigma - K_ {i}/r)`$.

For $`i = 1`$ this gives $`r R_ {u_ {1}} - 1 \le r/(r - \sigma - e_ {Q}/r) - 1`$. Adding the two parts proves the lemma. When $`D = 0`$ there is no path branch, and the extra term $`r/(r - \sigma) - 1 > 0`$ only weakens the bound. $`\square`$

The right-hand side decreases in $`r`$: the first term clearly does, and the second does because $`\sigma + e_ {Q}/r`$ decreases in $`r`$. So the bound may be evaluated at any lower bound $`r_ {0} \le r`$ at which its hypotheses hold.

**How Lemma R is used.** Since $`j \le r^2 - d`$, a value $`j \ge 1`$ is impossible if the right-hand side, evaluated at $`r_ {0} = \sqrt{N_ {0}}`$, is below $`j`$ for every split $`T' + e_ {Q} = E + j`$. The case $`D = 0`$ is covered by the split $`e_ {Q} = 0`$, $`T' = E + j`$.

## The argument for $`52 \le n \le 199`$

Fix $`n`$ with $`52 \le n \le 199`$, and let $`T`$ be a gap minimiser of order $`n`$.

Let $`G_ {n}`$ be the certified upper bound for $`\min_ {k} g(C(k, n-2k))`$ in `outputs/comet_table.txt`, enlarged by the factor $`1 + 10^{-15}`$ to absorb the 20-digit printing. Then $`g \le G_ {n}`$.

By (4.1), $`R^2 \le n - 1`$. So

```math
\eta = 2Rg \le \eta_n := 2\sqrt{n-1}\, G_n .
```

The following steps are checked for every such $`n`$ by the scripts named in brackets.

### Step 0: $`\lambda_ {2} > 2`$ (replaces CCZ (5.2))

For $`n \ge 24`$ the table gives $`G_ {n} < 4/(n-3)^2 < 8/(n+1)^2`$ and $`G_ {n} < 1/162`$.

The proof of CCZ Lemma 5.1 shows that for $`n \ge 10`$ the only trees of order $`n`$ with $`\rho \le 2`$ are $`P_ {n}`$, $`Y(1,1,n-3)`$ and $`C(2,n-4)`$. Their gaps are at least $`12/(n+1)^2`$, $`8/(n-1)^2`$ and $`4/(n-3)^2`$ respectively, all larger than $`G_ {n}`$. So $`\rho(T) > 2`$.

Then (5.1) gives $`\rho(T) > 2 + 1/162`$, and $`\beta = \rho(T) - g > 2 + 1/162 - G_ {n} > 2`$. So all of CCZ Section 6 applies.

Fix the decomposition of Lemma 6.1 and put $`N_ {0} = \lfloor \beta^2 \rfloor`$. We use the following facts.

- From $`\beta \le r_ {i}`$ we get $`N_ {i} \ge N_ {0}`$.
- By (6.8), $`\beta^2 \le r_ {i}^2 \le R^2 \le \beta^2 + \eta`$. As $`\eta_ {n} < 1`$, this gives $`N_ {i} \in \{N_ {0}, N_ {0}+1\}`$.
- Since $`r_ {i} \ge \beta > 2`$, (5.1) gives $`r_ {i} > 2 + 1/162`$. Hence $`\beta^2 \ge r_ {i}^2 - \eta > (2 + 1/162)^2 - \eta_ {n} > 4.001`$.
- By (4.1), $`h_ {i} \ge N_ {i} + 1`$. So $`n \ge 2N_ {0} + 2`$.

The third fact is not stated in the original write-up. It is needed because `feasible3.py` only scans $`\beta^2 \ge 4.001`$ when $`N_ {0} = 4`$. As $`\beta \to 2`$ the Lemma 6.5 bound tends to 0, so this cut-off cannot be dropped. The referee's code uses the exact bound $`(2+1/162)^2 - \eta_ {n}`$.

### Step A: a finite list of $`(N_ {0}, E)`$ (`feasible3.py`)

CCZ's proof of Lemma 6.5 gives, in both alternatives (multiplier 1 from Lemmas 6.2 and 6.4),

```math
g \ge p_1(w_1)\, p_2(w_2)\, (1 - y^{-1})^2\, y^{-(n - N_1 - N_2 - E)/2} .
```

Since $`y > 1`$ and $`N_ {1} + N_ {2} \ge 2N_ {0}`$, the exponent may be replaced by $`-(n - 2N_ {0} - E)/2`$.

The factor $`p_ {1}(w_ {1})p_ {2}(w_ {2})`$ is bounded below by the larger of two quantities:

- the CCZ bound $`\beta(\beta-1)/(n - 2\beta - 2)`$ (Lemma 6.3 and AM–GM);
- the Lemma M bound at $`r^2 = \beta^2`$ and defect $`E`$, which is valid because $`E_ {i} \le E`$ and $`r_ {i} \ge \beta`$.

The number $`y`$ is monotone in $`R^2 \in [\beta^2, \beta^2 + \eta_ {n}]`$.

For each $`N_ {0}`$ the script splits $`\beta^2 \in [N_ {0}, N_ {0}+1)`$ into 128 pieces and evaluates the lower bound on each piece in interval arithmetic (30 digits). The pair $`(N_ {0}, E)`$ is excluded when the bound exceeds $`G_ {n}`$ on every piece. Let $`E^{\ast}(N_ {0})`$ be the largest non-excluded $`E`$.

For $`52 \le n \le 199`$ the surviving values are $`7 \le N_ {0} \le 31`$ and $`E^{\ast} \le 3`$.

The original script stops increasing $`E`$ at the first excluded value. That shortcut is not justified, because the Lemma M factor decreases with $`E`$; at $`n = 40, 41`$ it in fact misses $`(N_ {0}, E) = (5, 1)`$. The copy here tests every $`E`$. For $`n \ge 52`$ the output is identical to the original's.

### Step B: Theorem 6.7 with parameters (`thm67_check.py`)

For each surviving $`N_ {0}`$ and each value $`e \in \{0, \dots, E^{\ast}(N_ {0})\}`$ of the total defect, the script checks the following.

Write $`r_ {0} = \sqrt{N_ {0}}`$ throughout. All bounds are evaluated at $`r_ {0} \le r_ {i}`$; each is monotone in the right direction.

**B1. The hub degree is forced.** Take every component defect $`E_ {i} \le e`$, and every $`j`$ with $`1 \le j \le \lfloor E_ {i} + r_ {0}/(r_ {0}-1)\rfloor`$; by Lemma J these are the only possible values of $`j \ge 1`$. Each such $`j`$ must be excluded by (a) or (b).

(a) The criterion behind CCZ's step "Suppose $`j \ge 1`$":

```math
N_0 > \Phi(E_i + j), \qquad j\big(N_0 - \Phi(E_i + j)\big) \ge \min\Big(E_i + j + 1,\ \Big\lfloor (E_i+1)\frac{2r_0-1}{r_0-1}\Big\rfloor\Big).
```

This contradicts $`j \le r^2 - d < s/(r^2 - \Phi(E_ {i}+j))`$, which follows from Lemma 4.4 with Lemma 0(1). The bound on $`s`$ comes from Lemma 0(1) and Lemma 4.2. The inequality is strict as in the proof of Lemma 0(2).

(b) The Lemma R bound at $`r_ {0}`$ is $`< j`$ for every split $`T' + e_ {Q} = E_ {i} + j`$.

Conclusion: $`d_ {i} = N_ {i}`$ for both components, and Lemma 0(2) applies.

**B2. Both hubs have the same degree.** The script checks

```math
N_0 > \Phi(e), \qquad \frac{e+1}{N_0 - \Phi(e)} + \eta_n < 1 .
```

By Lemma 0(2), $`r_ {i}^2 \in [N_ {i}, N_ {i} + \delta_ {i})`$ with $`\delta_ {i} = (E_ {i}+1)/(N_ {i} - \Phi(E_ {i}))`$, and $`\delta_ {i}`$ is at most the fraction above. Since $`|r_ {1}^2 - r_ {2}^2| \le \eta`$, this forces $`N_ {1} = N_ {2} =: N \in \{N_ {0}, N_ {0}+1\}`$. This generalises the separation argument after (6.13).

**B3. No positive defect.** For $`e \ge 1`$ and each $`N \in \{N_ {0}, N_ {0}+1\}`$ with $`A = n - 2N \ge 2`$, the script checks

```math
m^{\ast}\cdot \mathrm{mass}\cdot (1 - 1/y_{\mathrm{lo}})^2\, y_{\mathrm{hi}}^{-(A - e)/2} > G_n .
```

The ingredients are as follows.

- The mass term is $`\min`$ over $`E_ {1} + E_ {2} = e`$ of $`\big(\prod_ {i} (2 + 2(E_ {i}+1)/(N - \Phi(E_ {i}))^2)^{-1}\big)^{1/2}`$. This is Lemma 0(2) with $`x = N`$, generalising (6.14).
- Next, $`y_ {\mathrm{lo}} = N - 2 - 1/(N-3)`$. This is valid because $`R^2 \ge N`$ implies $`y > N - 3`$, and then $`y = R^2 - 2 - 1/y`$.
- Next, $`y_ {\mathrm{hi}} = R^2_ {\mathrm{hi}} - 2 - 1/(R^2_ {\mathrm{hi}} - 2)`$. Here $`R^2_ {\mathrm{hi}} = N + \delta(N, \lfloor e/2\rfloor) + \eta_ {n}`$, because the component with the smaller defect has $`E_ {i} \le \lfloor e/2 \rfloor`$. This generalises (6.15).
- The multiplier is $`m^{\ast} = \min\big(\max(1, 4/(2+\varepsilon)),\ 2/(1 + 1/y_ {\mathrm{lo}})\big)`$. The first entry covers an edge centre (Lemmas 6.2 and 6.6), the second a vertex centre (CCZ, proof of Lemma 6.5).

The bound on $`\varepsilon`$ generalises (6.16). Put $`u = \sqrt{N_ {0} - \eta_ {n}} \le \beta`$ and $`M = \Phi(e)`$. Every non-Perron eigenvalue of $`H_ {i}`$ lies in $`(-\sqrt{M}, \sqrt{M})`$, by interlacing with $`\Vert A(H_ {i} - w_ {i})\Vert^2 < \Phi(E_ {i}) \le M`$.

Pair the root spectral weights as in CCZ. The kernels $`u/(u^2-\theta^2)`$ and $`(u^2+\theta^2)/(u^2-\theta^2)^2`$ increase in $`\theta^2`$ and decrease in $`u`$. The negative Perron pole carries weight $`s_ {i} = \alpha_ {i}^2 \le 1/2`$. So

```math
H_i^{\ast} \le H := \max\Big(\frac{u}{u^2 - M}, \frac{1}{4u}\Big), \qquad C_i^{\ast} \le C := \max\Big(\frac{u^2+M}{(u^2-M)^2}, \frac{1}{8u^2}\Big).
```

Since $`s_ {1} + s_ {2} \le 1`$, the numerator of (6.9) is at most $`C(1 + H^2)`$. When $`H < 1`$ this gives $`\varepsilon \le C(1+H^2)/(1-H^2)^2`$.

The hypotheses of Lemma 6.6 hold: $`\mu_ {i} < \sqrt{M} < u \le \beta`$, which the script checks as $`u^2 > M`$, and $`H_ {1}^{\ast}H_ {2}^{\ast} \le H^2 < 1`$.

The resulting lower bound for $`g`$ exceeds $`G_ {n} \ge g`$, a contradiction.

**B4. Fallback.** If B1, B2 or B3 fails for some $`e \ge 1`$, the script tries to exclude that total defect directly. It must succeed for every split $`E_ {1} + E_ {2} \le e`$.

- At least one component $`k`$ must pass B1; otherwise the check fails.
- For that component, Lemma 0(2) gives $`r_ {k}^2 \in [N_ {k}, N_ {k} + \delta_ {k})`$ with $`N_ {k} \in \{N_ {0}, N_ {0}+1\}`$. Hence $`\beta^2 \in [\max(N_ {0}, N_ {k} - \eta_ {n}),\ \min(N_ {0}+1, N_ {k} + \delta_ {k}))`$.
- Then the Lemma 6.5 chain is used with multiplier 1 and exponent $`-(n - N_ {0} - N_ {k} - e)/2`$.
- Each component mass is the best of three bounds: Lemma 0(2) for a component passing B1, Lemma M, and Lemma 6.3 with $`h_ {i} \le n - N_ {0} - 1`$.

For $`52 \le n \le 199`$ the fallback is needed in 72 cases, all with $`52 \le n \le 76`$ (see item 4 of the referee's checks).

**B5. Conclusion.** Only $`e = 0`$ survives, and it passes B1 and B2. The last paragraph of CCZ's proof of Theorem 6.7 then applies verbatim: both components are brooms with hub degree $`N`$, and $`T = C(N-1, n - 2N + 2)`$. By the comet table, exactly one $`k`$ attains the minimum. So the minimiser is unique.

**Result.** `thm67_check.py` prints `OK` for exactly $`n = 52, \dots, 199`$.

For $`n = 51`$ a single case fails: $`N_ {0} = 8`$, $`e = 2`$, where a component with defect 2 cannot be shown to have $`j = 0`$. For $`49 \le n \le 50`$, positive defect at $`N_ {0} \in \{8, 9\}`$ also fails; the bound reaches about $`0.95`$ to $`0.97`$ of what is needed. Smaller $`n`$ fail in further cases with $`4 \le N_ {0} \le 9`$, mostly at the hub-degree step B1.

## What each computation certifies

| Script | Certifies | Output |
|---|---|---|
| `comet_cert.py` | For $`20 \le n \le 199`$ and every $`0 \le k \le \lfloor (n-2)/2\rfloor`$, a rational interval containing $`g(C(k, n-2k))`$. | `outputs/comet_table.txt` |
| `feasible3.py` | Step A. | `outputs/feasible_out3.txt` (with Lemma M), `outputs/feasible_paperonly.txt` (`NOMASS=1`) |
| `thm67_check.py` | Step B (B1–B4) for every $`n`$, every surviving $`N_ {0}`$, every $`e \le E^{\ast}`$ and every split. | `outputs/thm67_out3.txt` |
| `comet_bf.py` | Theorem B at $`n = 24`$: exhaustive search over all 39,299,897 trees. | `outputs/bf24_part0..3.txt` |

More detail on each script:

- **`comet_cert.py`.** The eigenvalues of $`C(k,\ell)`$ are those of a zero-diagonal tridiagonal quotient of size $`\ell + 2`$ with off-diagonal products $`k, 1, \dots, 1, k`$, plus $`2k - 2`$ zeros. Approximate roots come from mpmath. Exact integer Sturm counts at dyadic rationals then certify that $`\lambda_ {1}`$ and $`\lambda_ {2}`$ lie in the printed intervals. A zero minor aborts the count. For each $`n`$ it prints the best $`k`$, its interval rounded to 20 digits, and the next $`k`$ with the ratio of their gaps; the closest case is a ratio of $`1.0000665`$ at $`n = 179`$. The separation test only compares the best $`k`$ with the $`k`$ of second-smallest upper bound. The referee's `referee/comet_indep.py` compares with the smallest lower bound over all other $`k`$.
- **`feasible3.py`.** mpmath interval arithmetic (outward rounding, 30 digits) and 7 levels of bisection in $`\beta^2`$.
- **`thm67_check.py`.** mpmath interval arithmetic, 40 digits. Every bound is used in its safe direction: lower ends of lower bounds, upper ends of upper bounds, integer floors taken of upper ends.
- **`comet_bf.py`.** Trees from `nauty-gentreeg`, eigenvalues from LAPACK `eigvalsh` in double precision. The minimum is $`C(5,14)`$ with gap $`1.7166 \times 10^{-4}`$. The best non-comet is $`2.724`$ times larger, far above the rounding error of about $`10^{-13}`$. This run is floating point, not interval-certified.

## Independent checks by the referee

Items 2, 3, 5 and 6 use code written from the mathematics, not from the original scripts. Item 4 instruments the original `thm67_check.py`. The code is in `referee/`, and its outputs are in `outputs/referee/`.

1. **Re-run.** All original scripts were re-run. They reproduce `comet_table.txt`, `feasible_out3.txt`, `feasible_paperonly.txt` and `thm67_out3.txt` byte for byte.
2. **Comet gaps by a second method (`comet_indep.py`).** The script keeps only the two hubs in a Schur complement. The eigenvalues above 2 are then the zeros above 2 of two strictly increasing functions:

   ```math
   F_{\pm}(z) = z - \frac{k}{z} - \frac{p_{L-2}(z) \pm 1}{p_{L-1}(z)}, \qquad L = \ell - 1.
   ```

   Here $`p_ {j}(z) = \det(zI - A(P_ {j}))`$, with $`p_ {-1} = 0`$ and $`p_ {0} = 1`$. The function $`F_ {+}`$ gives $`\lambda_ {1}`$ and $`F_ {-}`$ gives $`\lambda_ {2}`$. Their signs at dyadic points are computed exactly in integers. For $`k \le 2`$ the comet is a path or $`C(2, n-4)`$, and the lower bounds from the proof of CCZ Lemma 5.1 are used. The script covers all $`k`$ and all $`20 \le n \le 199`$. It gives the same best $`k`$ for every $`n`$, and upper bounds that agree with `comet_table.txt` to all printed digits; the largest relative difference is $`4 \times 10^{-20}`$. It also checks rigorously that the best $`k`$ beats every other $`k`$, comparing with the smallest lower bound over all of them. The smallest margin is a factor $`1.0000665`$, at $`n = 179`$.
3. **Steps 0, A and B re-implemented (`thm67_indep.py`).** This version differs from the original in five ways:
   - it tests every $`E`$ in Step A;
   - it uses the exact lower bound $`(2+1/162)^2 - \eta_ {n}`$ for $`\beta^2`$;
   - it uses the exact $`y(R^2)`$ instead of the bounds on $`y`$;
   - it bisects the $`\beta^2`$-interval in the fallback;
   - it uses its own comet table, from item 2.

   It prints `OK` for exactly $`n = 52, \dots, 199`$, and fails at $`n = 51`$ in the same single case as the original. For $`n \ge 52`$ its lists of pairs $`(N_ {0}, E^{\ast})`$ agree with `feasible_out3.txt`, except at $`n = 79`$, where the sharper bound also removes $`(14, 2)`$.
4. **The fallback is essential (`rescue_count.py`).** The original Step B uses B4 in 72 cases. All have $`52 \le n \le 76`$ and $`(N_ {0}, e) \in \{(7,2), (8,2), (8,3), (9,3), (10,3)\}`$. Each time the trigger is that B1 fails for a component of defect 2 or 3.
5. **Stress tests of the lemmas (`lemma_tests.py`).** For a rooted tree with $`r > 2`$, the script checks Lemma 4.1 and the counting identities in the proof of Lemma J. It checks Lemma J, Lemma 0 (both parts) and Lemma M. It checks Lemma R and its two intermediate bounds (the off-path sum and the path-branch resolvent). Finally, it checks that neither exclusion criterion of B1 ever rules out a value of $`j`$ that actually occurs. When several Perron maxima are equally near the root, each is tested. The tests run in floating point with tolerance $`10^{-9}`$, on two families:
   - every rooted tree with 5 to 17 vertices: 1,324,251 rooted cases, of which 185,870 satisfy the hypotheses of Lemma R;
   - 20,000 random trees with up to about 90 vertices, drawn from Prüfer sequences and from hub-heavy shapes close to double comets, with 6 roots each: 119,568 rooted cases.

   No violation was found.
6. **Brute force over all trees (`bf_indep.py`).** Trees come from `nauty-gentreeg -p`, and the two largest eigenvalues from LAPACK in double precision. The tree counts agree with OEIS A000055, for example 14,828,074 trees for $`n = 23`$.

   For every $`4 \le n \le 23`$ the minimum is attained by exactly one tree, and that tree is a balanced double comet:
   - the path for $`n \le 8`$;
   - $`C(2, n-4)`$ for $`9 \le n \le 11`$;
   - $`C(3, n-6)`$ for $`12 \le n \le 15`$;
   - $`C(4, n-8)`$ for $`16 \le n \le 20`$;
   - $`C(5, n-10)`$ for $`21 \le n \le 23`$.

   This agrees with the Liu–Ning table and with `comet_table.txt`. The smallest gap of a non-comet is at least $`1.11`$ times the minimum (at $`n = 8`$), and at least $`2.2`$ times it for $`18 \le n \le 23`$. Orders 2 and 3 have a single tree, which is a path. The original run for $`n = 24`$ (`comet_bf.py`, outputs `outputs/bf24_part*.txt`) was not repeated by the referee. Its code was read line by line. Its four parts contain 39,299,897 trees in total, which is the OEIS value. They give the minimiser $`C(5,14)`$, which matches `comet_table.txt`, and a non-comet margin of $`2.724`$.
7. **Things found and fixed.**
   - The $`\beta^2 \ge 4.001`$ cut-off needed the argument now given in Step 0.
   - The early stop in Step A was unjustified.
   - The comet separation test in `comet_cert.py` compares with one other $`k`$ only.

   None of these changes the range $`52 \le n \le 199`$.

## Reproduce

You need Python 3 with `mpmath` (version 1.3.0 was used) and `numpy`. The tree enumerations and lemma tests also need `networkx` and nauty's `gentreeg`, installed as `nauty-gentreeg` (Debian package `nauty`).

```sh
sh run_all.sh               # about 10 minutes on one core: comet table, Step A, Step B
                            # prints the n for which Step B passes: 52 53 ... 199
sh referee/run_referee.sh   # about 1.5 hours: the independent checks listed above
```

The brute force at $`n = 24`$ (about 1.5 hours on one core) is the commented command at the end of `run_all.sh`. The referee's version is `python3 referee/bf_indep.py 24`. All scripts are deterministic, and `run_all.sh` reproduces the files in `outputs/` exactly.

Files:

- `comet_cert.py`, `feasible3.py`, `thm67_check.py`, `comet_bf.py` are the original scripts. The referee read them line by line.
- `feasible3.py` carries the referee patches described in Step A, marked `REFEREE` in the code. The other three are unchanged.
- `outputs/` holds their outputs. `outputs/bf24_part*.txt` comes from the original $`n = 24`$ run.
- `referee/` holds the independent code, with its outputs in `outputs/referee/`.

## Prior work

- I. Jovović, T. Koledin, Z. Stanić, *Trees with small spectral gap*, Ars Math. Contemp. 14 (2018) 197–207, [doi:10.26493/1855-3974.992.68d](https://doi.org/10.26493/1855-3974.992.68d). This paper states the conjecture and verifies it by computer for $`n \le 20`$.
- L. Liu, B. Ning, *Unsolved problems in spectral graph theory*, [arXiv:2305.10290](https://arxiv.org/abs/2305.10290), Conjecture 19. It lists the unique minimisers for $`n \le 20`$, for example $`C(4, n-8)`$ for $`16 \le n \le 20`$, which agrees with `outputs/comet_table.txt` and the brute force here.
- D. Cai, Z. Chen, X.-D. Zhang, [arXiv:2610.02913](https://arxiv.org/abs/2610.02913). This proves the conjecture for $`n \ge 200`$, and says that "the remaining orders" are $`21 \le n \le 199`$. Their Section 8 asks for the optimal integer parameter and its uniqueness. `outputs/comet_table.txt` answers this for $`20 \le n \le 199`$: the minimising $`k`$ is unique there. Only v1 of the preprint exists (checked on 2 Dec 2026).
- H. Kumar, B. Mohar, S. Pragada, H. Zhan, [arXiv:2601.10036](https://arxiv.org/abs/2601.10036), also state the conjecture.
- CCZ cite a conference abstract by W. Hou (Cumberland Conference, May 2026). It announces progress on minimum gaps of trees and graphs without stating a theorem or a threshold.
- [arXiv:2609.37774](https://arxiv.org/abs/2609.37774) concerns the analogous double-kite problem for connected graphs, not trees.
- The GitHub project [incrediblecrab/armchair-mathematics](https://github.com/incrediblecrab/armchair-mathematics) records the conjecture in `results/arxiv-sweeps/extract/2610.02913v1.md` as open for $`21 \le n \le 199`$. It also records the CCZ Section 8 question. No progress on either is recorded there.

We searched the web and GitHub code on 2 Dec 2026 for "double comet", "double-comet conjecture", "balanced double comet", "Koledin" and "trees with small spectral gap". We found no other work on the conjecture and no result lowering the threshold 200. One possibly relevant source could not be read from our environment: H. Kumar's SFU thesis *Extremal problems in spectral graph theory* (September 2026).

## Status

- **Not peer reviewed.** The note was prepared with assistance from Claude (Anthropic). The argument and the original scripts came from an AI-assisted search. A separate Claude instance refereed them: it checked the proofs by hand, re-ran every script, and wrote the independent code in `referee/`.
- **Depends on CCZ.** Theorem A uses CCZ's Lemmas 4.1–4.4, 5.1 and 6.1–6.6, and the final paragraph of their proof of Theorem 6.7. These are used as published and were not re-proved here. The exceptions are the parts restated as Lemma 0 and the generalised (6.16), whose derivations are given above.
- **Proved here.** The new Lemmas J, M and R are proved in full above. They were also tested numerically with no violation.
- **Certification.** The computations behind Theorem A use exact integer arithmetic and outward-rounded interval arithmetic. Theorem B is a double-precision floating-point computation, with large margins but no interval certificate.
- **Open.** The range $`25 \le n \le 51`$ is still open. At $`n = 51`$ a single case remains: $`N_ {0} = 8`$, total defect 2, with one component of defect 2 whose hub degree is not forced. Possible next steps are exact inertia counts for the explicit families with total defect at most 2, a sharper version of Lemma M, or an exhaustive search at $`n = 25`$ (104,636,890 trees).
