# Domination in token graphs of stars

A note on Conjecture 7.2 of E. Acosta Troncoso, C. Hernández-Cruz and A. L. Trujillo-Negrete, "Token graphs of stars", [arXiv:2611.11191](https://arxiv.org/abs/2611.11191) (v1, November 2026).

Summary.

1. The conjecture is not open. It is Theorem 1 of Kalinowski and Leck, Discrete Applied Mathematics 357 (2024), which the paper does not cite.
2. We give a shorter proof of that known theorem. Its main step is a degree inequality in the style of the maximum-degree proof of Mantel's theorem.
3. For four tokens we give an explicit independent dominating set of asymptotic size $\frac{17}{27}\binom{n}{3}$. We found no earlier source for it. The same constant was already known for domination without the independence requirement (Balogh, Katona, Linz and Tuza, 2021).

## 1. What the paper conjectures

Let $S_n$ be the star with centre $0$ and $n$ leaves $1, \dots, n$. The $k$-token graph $F_k(S_n)$ has the $k$-subsets of $\{0, \dots, n\}$ as vertices. Two of them are adjacent when their symmetric difference is an edge of $S_n$, that is, a pair $\{0, i\}$.

A vertex either contains the centre, $\{0\} \cup X$ with $X$ a $(k-1)$-set of leaves, or it is a $k$-set $B$ of leaves. The only adjacencies are $\{0\} \cup X \sim B$ with $X \subset B$. So $F_k(S_n)$ is the bipartite inclusion graph between the $(k-1)$-subsets and the $k$-subsets of an $n$-set (Theorem 3.1 of the paper).

Conjecture 7.2 of the paper states that for every $n \ge 3$

$$
\gamma(F_3(S_n)) = \binom{n}{2} - \left\lfloor \frac{(n+1)^2}{8} \right\rfloor ,
$$

where $\gamma$ is the domination number. The paper proves the upper bound (its Theorem 4.9), the asymptotic version (its Corollary 4.10), and reports that integer programming confirms the formula for $3 \le n \le 10$.

## 2. The conjecture is already a theorem

In the notation of the literature on levels of the Boolean lattice, $F_3(S_n)$ is the graph $G_{3,2}$: its vertices are the 2-subsets and 3-subsets of $[n]$, and $A \sim B$ when $A \subset B$. Theorem 1 of

> T. Kalinowski and U. Leck, "Independent domination in the graph defined by two consecutive levels of the $n$-cube", Discrete Applied Mathematics 357 (2024) 161–172, [doi:10.1016/j.dam.2024.05.028](https://doi.org/10.1016/j.dam.2024.05.028), [arXiv:2311.05327](https://arxiv.org/abs/2311.05327)

states

$$
i(G_{3,2}) = \gamma(G_{3,2}) = \binom{n}{2} - \left\lfloor \frac{(n+1)^2}{8} \right\rfloor .
$$

This is the statement of Conjecture 7.2, for the domination number itself, not only for independent domination. The paper's star has $n$ leaves, so $F_3(S_n)$ and $G_{3,2}$ live on the same $n$. Kalinowski and Leck also determine all dominating sets of minimum size (their Theorem 2). The lineage is as follows.

- Badakhshian, Katona and Tuza (DAM 266, 2019) gave the same construction and conjectured that it is optimal (their Conjecture 2).
- Balogh, Katona, Linz and Tuza (European J. Combin. 91, 2021) proved the asymptotic version.
- Grüttmüller, Hartmann, Kalinowski, Leck and Roberts (Electron. J. Combin. 16, 2009, R69) had already solved the independent version, under the name "maximal flat antichains of minimum size".

The upper-bound constants in the paper's Theorem 1.2 for general $k$ also appear earlier. They are Theorem 14 of Gerbner et al. (2012) and Proposition 5.3 of Balogh–Katona–Linz–Tuza (2021); see [Prior work](#prior-work).

## 3. A shorter proof of the known theorem

Let $L = \{1, \dots, n\}$ be the set of leaves. For a graph $H$ write $e$ for the number of edges and $t$ for the number of triangles. Write $m_1$ for the number of edges that lie in at least one triangle and $m_0 = e - m_1$ for the others. Put

$$
\Phi(H) = e + m_1 - 2t .
$$

### Lemma 1 (reduction)

Let $D$ be a dominating set of $F_3(S_n)$. Let $D_2 = \{X : \{0\} \cup X \in D\}$ and let $D_3$ be the set of 3-sets of leaves in $D$. Let $H$ be the graph on $L$ whose edges are the pairs not in $D_2$. Then

$$
\lvert D \rvert \ge \binom{n}{2} - \frac{\Phi(H)}{2} .
$$

Proof.

- (a) Let $B$ be a triangle of $H$. Its neighbours in $F_3(S_n)$ are the three vertices $\{0\} \cup X$ with $X \subset B$, and none of them is in $D$. Hence $B \in D_3$. So $D_3$ contains all $t$ triangles of $H$.
- (b) Let $X$ be an edge of $H$. Then $\{0\} \cup X \notin D$, and its neighbours are the 3-sets containing $X$. Hence some member of $D_3$ contains $X$.
- (c) Let $X$ be an edge of $H$ in no triangle. By (b), some member of $D_3$ contains it, and that member is not a triangle of $H$. A 3-set that is not a triangle of $H$ contains at most two edges of $H$. So $D_3$ has at least $m_0/2$ members that are not triangles of $H$.

Therefore

$$
\lvert D \rvert = \binom{n}{2} - e + \lvert D_3 \rvert \ge \binom{n}{2} - e + t + \frac{m_0}{2} = \binom{n}{2} - \frac{e + m_1 - 2t}{2} . \qquad \square
$$

### Lemma 2 (key inequality)

Let $H$ be a graph on $n$ vertices and let $v$ be a vertex. Let $N$ be the neighbourhood of $v$ and $R = V(H) \setminus N$, so that $v \in R$. Then

$$
e + m_1 - 2t \le d(v) + \sum_{u \in R} d(u) .
$$

Consequently $\Phi(H) \le \Delta (n + 1 - \Delta) \le \lfloor (n+1)^2/4 \rfloor$, where $\Delta$ is the maximum degree.

Proof. Write $e(R)$ and $e(N)$ for the numbers of edges inside $R$ and inside $N$, and $e(R,N)$ for the number of edges between them. Since $\sum_{u \in R} d(u) = 2e(R) + e(R,N)$ and $e = e(R) + e(R,N) + e(N)$, the claim is equivalent to

$$
m_1 - 2t \le d(v) + e(R) - e(N) .
$$

We count the edges that lie in a triangle.

- Inside $R$ there are at most $e(R)$ of them, and inside $N$ at most $e(N)$.
- Between $R$ and $N$, at most $d(v)$ are incident with $v$.
- Every other such edge is $uw$ with $u \in R \setminus \{v\}$ and $w \in N$. Since $u$ is not adjacent to $v$, every triangle through $uw$ avoids $v$. Assign to $uw$ one triangle through it. A triangle has either $0$ or $2$ edges between $R$ and $N$. So at most $2t'$ edges are counted here, where $t'$ is the number of triangles avoiding $v$.
- The triangles through $v$ correspond to the edges inside $N$, so $t' = t - e(N)$.

Adding up, $m_1 \le e(R) + e(N) + d(v) + 2(t - e(N))$, which is the claim.

For the consequence, take $v$ of maximum degree. Then $\lvert R \rvert = n - \Delta$ and every degree is at most $\Delta$, so the right-hand side is at most $\Delta + (n - \Delta)\Delta$. Finally, $\Delta (n+1-\Delta) \le (n+1)^2/4$, and the left-hand side is an integer. $\square$

### Theorem (Kalinowski–Leck 2024)

For every $n \ge 3$,

$$
\gamma(F_3(S_n)) = i(F_3(S_n)) = \binom{n}{2} - \left\lfloor \frac{(n+1)^2}{8} \right\rfloor .
$$

Lower bound. Lemmas 1 and 2 give $\lvert D \rvert \ge \binom{n}{2} - (n+1)^2/8$ for every dominating set $D$. Since $\lvert D \rvert$ is an integer, $\lvert D \rvert \ge \binom{n}{2} - \lfloor (n+1)^2/8 \rfloor$.

Upper bound. This is the book construction of Badakhshian–Katona–Tuza, also Theorem 4.9 of the source paper.

- Let $s = \lfloor (n+2)/4 \rfloor$ and $p = n - 2s$; then $p \ge 1$ for $n \ge 3$. Split $L$ into $\{a_1, b_1, \dots, a_s, b_s\}$ and a set $P$ of size $p$.
- Let $H$ have the edges $a_i b_i$ and all edges $uq$ with $u \in \{a_1, \dots, b_s\}$ and $q \in P$. Every triangle of $H$ contains a matching edge $a_i b_i$, because $P$ is independent and distinct matching edges are not joined. So the triangles are exactly the sets $\{a_i, b_i, q\}$ with $q \in P$, and every edge lies in one of them.
- Let $D$ consist of the vertices $\{0\} \cup X$ for the non-edges $X$ of $H$, together with the triangles of $H$.
- $D$ is dominating. A vertex $\{0\} \cup X$ outside $D$ has $X$ an edge of $H$, which lies in a triangle in $D$. A 3-set outside $D$ is not a triangle, so it contains a non-edge $X$, and $\{0\} \cup X \in D$.
- $D$ is independent, because every pair inside a triangle of $H$ is an edge of $H$.
- $H$ has $s(2p+1)$ edges and $sp$ triangles, so $\lvert D \rvert = \binom{n}{2} - s(2p+1) + sp = \binom{n}{2} - s(n + 1 - 2s)$.
- Checking each residue of $n$ modulo $4$ gives $s(n+1-2s) = \lfloor (n+1)^2/8 \rfloor$. Writing $n = 4m + r$, the value is $m(2m+1)$, $2m(m+1)$, $(m+1)(2m+1)$ and $2(m+1)^2$ for $r = 0, 1, 2, 3$.

Since $\gamma \le i$, both parameters equal the formula. $\square$

### How this compares with the published proof

Kalinowski and Leck prove $e - t - m_0/2 \le \lfloor (n+1)^2/8 \rfloor$ (their Lemma 2.2), that is, $\Phi \le 2 \lfloor (n+1)^2/8 \rfloor$. Their proof adapts the triangle double counting of Grüttmüller et al. (2009). It sums a local identity over all triangles and then argues by $n \bmod 4$. Their reduction (Lemma 2.1) is essentially our Lemma 1.

Lemma 2 replaces that computation with a few lines. Neither bound implies the other.

- $\Delta(n+1-\Delta)$ is smaller when $\Delta$ is far from $(n+1)/2$.
- For $n \equiv 1 \pmod 4$, their bound $2\lfloor (n+1)^2/8 \rfloor = (n+1)^2/4 - 1$ is smaller by one. In the computer check, the largest $\Phi$ is $8$ for $n = 5$ and $24$ for $n = 9$, as their bound predicts.

Only the rounded bound is needed for the theorem. Kalinowski and Leck's characterisation of the extremal sets (their Theorem 2) is not reproved here.

Lemma 2 holds with equality for some graphs, for example the book graphs of the construction and $K_3 \square K_3$.

## 4. Four tokens: an independent dominating set with constant 17/27

$F_4(S_n)$ is the inclusion graph of the 3-subsets and 4-subsets of $[n]$, called $G_{4,3}$ in the literature. A 3-uniform hypergraph $H$ on $[n]$ is called well-covered if every edge lies in a complete 4-set, that is, a 4-set all of whose four 3-subsets are edges. Such an $H$ gives an independent dominating set $D(H)$, made of two parts:

- the vertices $\{0\} \cup X$ for the 3-sets $X$ that are not edges of $H$;
- the complete 4-sets of $H$.

It has size $\binom{n}{3} - e(H) + c(H)$, where $c(H)$ is the number of complete 4-sets. Every independent dominating set arises this way (Kalinowski–Leck, Section 3; Gerbner et al., Lemma 9).

Known bounds, with $\pi_4$ the Turán density of the complete 3-graph on four vertices:

- $\gamma(F_4(S_n)) \ge (1 - \frac{2}{3}\pi_4 - o(1))\binom{n}{3}$, from Gerbner et al. (2012), Theorem 14, for $i$, and Balogh–Katona–Linz–Tuza (2021), Theorem 5.1, for $\gamma$.
- $\gamma(F_4(S_n)) \le (\frac{17}{27} + o(1))\binom{n}{3}$, from Balogh–Katona–Linz–Tuza (2021), Proposition 5.3, by a Frankl–Rödl covering argument. The source paper's Theorem 4.11 is an explicit version. Neither set is independent.
- $i(F_4(S_n)) \le (0.691 + o(1))\binom{n}{3}$, from Kalinowski–Leck (2024), Theorem 3 with $k = 3$. This was the best published constant for independent domination that we found.

If Turán's conjecture $\pi_4 = 5/9$ holds, the lower bound is $\frac{17}{27}$.

### Proposition

Let $q \equiv 1$ or $3 \pmod 6$ and $n = 3q$. Then $F_4(S_n)$ has an independent dominating set of size

$$
\binom{3q}{3} - \frac{5q}{6}(2q+1)(q-1) .
$$

Consequently, $i(F_4(S_n)) \le \frac{17}{27}\binom{n}{3} + O(n^2)$ for all $n$.

We found no earlier source for this independent construction. The asymptotic constant $\frac{17}{27}$ itself is not new for $\gamma$.

### Construction

Take three disjoint copies $V_0, V_1, V_2$ of $\mathbb{Z}_q$. We write $a, a'$ for elements of $V_0$, $b$ for elements of $V_1$ and $c$ for elements of $V_2$, and use the arithmetic of $\mathbb{Z}_q$ across the copies. The hypergraph $H^\ast$ consists of five kinds of triples.

- (R) Rainbow triples $\{a, b, c\}$ with $c \ne 2a$. These are Turán's rainbow triples minus the $q^2$ triples $\{a, b, 2a\}$.
- (T) Triples with two points in $V_j$ and one point in $V_{j+1}$, for $j = 0, 1, 2$ with indices modulo $3$. Together with all rainbow triples these form Turán's 3-graph.
- (S) Spines $\{a, a', a + a'\}$ with $a \ne a'$ in $V_0$ and $a + a' \in V_2$.
- (B1) The blocks of a Steiner triple system on $V_1$.
- (B2) The blocks of a Steiner triple system on $V_2$.

Steiner triple systems exist because $q \equiv 1, 3 \pmod 6$. Let $D = D(H^\ast)$.

### Proof

Describe a set by its type $(x_0, x_1, x_2)$, where $x_j$ is the number of its points in $V_j$. The edges of $H^\ast$ have these types:

| type | edges of $H^\ast$ |
|---|---|
| $(1,1,1)$ | all rainbow triples except $\{a, b, 2a\}$ |
| $(2,1,0)$, $(0,2,1)$, $(1,0,2)$ | all triples of the type |
| $(2,0,1)$ | the spines only |
| $(0,3,0)$, $(0,0,3)$ | the Steiner blocks only |

No triple of the remaining types $(3,0,0)$, $(1,2,0)$ or $(0,1,2)$ is an edge.

Step 1: the complete 4-sets. We go through the types of a 4-set $Q$.

- $(4,0,0)$, $(3,1,0)$, $(3,0,1)$: $Q$ has a face of type $(3,0,0)$, which is not an edge.
- $(0,4,0)$, $(0,0,4)$: all four faces would be Steiner blocks, but two blocks share at most one point.
- $(2,2,0)$, $(1,3,0)$, $(1,2,1)$: $Q$ has a face of type $(1,2,0)$.
- $(0,2,2)$, $(0,1,3)$, $(1,1,2)$: $Q$ has a face of type $(0,1,2)$.
- $(2,0,2)$, say $Q = \{a, a', c, c'\}$: the faces $\{a, a', c\}$ and $\{a, a', c'\}$ would both be spines, forcing $c = a + a' = c'$.
- $(0,3,1)$: the faces are the triple in $V_1$ and three faces of type $(0,2,1)$. So $Q$ is complete if and only if $Q = T \cup \{c\}$ with $T$ a block on $V_1$.
- $(1,0,3)$: in the same way, $Q$ is complete if and only if $Q = T \cup \{a\}$ with $T$ a block on $V_2$.
- $(2,1,1)$, say $Q = \{a, a', b, c\}$: the face $\{a, a', b\}$ is an edge. The face $\{a, a', c\}$ is an edge if and only if $c = a + a'$. The faces $\{a, b, c\}$ and $\{a', b, c\}$ are edges if and only if $c \ne 2a$ and $c \ne 2a'$. If $c = a + a'$, then $c \ne 2a$ and $c \ne 2a'$, because $a \ne a'$. So $Q$ is complete if and only if $c = a + a'$.

So the complete 4-sets are exactly:

- the sets $\{a, a', b, a + a'\}$;
- the sets $T \cup \{c\}$ with $T$ a block on $V_1$;
- the sets $T \cup \{a\}$ with $T$ a block on $V_2$.

Step 2: $H^\ast$ is well-covered. We exhibit a complete 4-set from Step 1 through each kind of edge.

- A rainbow edge $\{a, b, c\}$ with $c \ne 2a$: put $a' = c - a$. Then $a' \ne a$, and $\{a, a', b, c\}$ is complete.
- An edge $\{a, a', b\}$: use $\{a, a', b, a + a'\}$.
- A spine $\{a, a', a + a'\}$: use $\{a, a', b, a + a'\}$ for any $b$.
- An edge $\{b, b', c\}$: let $T$ be the block on $V_1$ containing $b$ and $b'$, and use $T \cup \{c\}$. A block on $V_1$ is also covered by $T \cup \{c\}$ for any $c$.
- An edge $\{c, c', a\}$, or a block on $V_2$: in the same way, use $T \cup \{a\}$.

Hence $D$ is an independent dominating set.

Step 3: the count. The edge counts are:

- (R): $q^3 - q^2$;
- (T): $3q\binom{q}{2}$;
- (S): $\binom{q}{2}$;
- (B1) and (B2): $2 \cdot \frac{q(q-1)}{6}$.

The complete 4-sets number

$$
q\binom{q}{2} + 2q \cdot \frac{q(q-1)}{6} = \frac{5}{6}q^2(q-1) .
$$

So $e(H^\ast) - c(H^\ast) = \frac{5}{3}q^2(q-1) + \frac{5}{6}q(q-1) = \frac{5q}{6}(2q+1)(q-1)$, and $\lvert D \rvert = \binom{3q}{3} - e(H^\ast) + c(H^\ast)$ is the stated size.

Since $\frac{5}{6}q^2 \cdot 2q / \binom{3q}{3} \to \frac{10}{27}$, the size is $(\frac{17}{27} + o(1))\binom{n}{3}$.

Step 4: general $n$. Consecutive admissible values of $q$ ($1, 3, 7, 9, 13, 15, \dots$) differ by at most $4$. So the largest admissible $q$ with $3q \le n$ leaves at most $11$ further points. Put them in no edge. $H^\ast$ stays well-covered, $e - c$ is unchanged, and $\lvert D \rvert = \binom{n}{3} - \frac{5q}{6}(2q+1)(q-1) = \frac{17}{27}\binom{n}{3} + O(n^2)$. $\square$

Remarks.

- The bound is asymptotic. For $n = 3q$ the ratio $\lvert D \rvert / \binom{n}{3}$ approaches $\frac{17}{27}$ from below; it is $0.583$, $0.605$ and $0.610$ for $q = 3, 7, 9$.
- For other $n$ the padding is wasteful. For $n = 30$ it gives $2920$, while Example 2 of Kalinowski–Leck gives $2686$.
- For $n = 3q$ with $q = 3, 7, 9$ the set is smaller than the explicit (non-independent) sets in the proof of Theorem 4.11 of the source paper: $49$, $805$ and $1785$ against $51$, $819$ and $1809$.

## 5. Exact values

| $n$ | $\binom{n}{2}$ | $\lfloor (n+1)^2/8 \rfloor$ | $\gamma(F_3(S_n)) = i(F_3(S_n))$ | computed directly in this repository |
|---|---|---|---|---|
| 3 | 3 | 2 | 1 | yes, $\gamma$ and $i$ |
| 4 | 6 | 3 | 3 | yes, $\gamma$ and $i$ |
| 5 | 10 | 4 | 6 | yes, $\gamma$ and $i$ |
| 6 | 15 | 6 | 9 | yes, $\gamma$ and $i$ |
| 7 | 21 | 8 | 13 | yes, $\gamma$ and $i$ |
| 8 | 28 | 10 | 18 | by the theorem (CP-SAT found 18 but did not close the gap in 600 s) |
| 9 | 36 | 12 | 24 | by the theorem |
| 10 | 45 | 15 | 30 | by the theorem |
| 11 | 55 | 18 | 37 | by the theorem |
| 12 | 66 | 21 | 45 | by the theorem |

Four tokens, the set of Section 4 for $n = 3q$:

| $n$ | $q$ | $\binom{n}{3}$ | size of $D$ | ratio |
|---|---|---|---|---|
| 9 | 3 | 84 | 49 | 0.583 |
| 21 | 7 | 1330 | 805 | 0.605 |
| 27 | 9 | 2925 | 1785 | 0.610 |
| 39 | 13 | 9139 | 5629 | 0.616 |

## Reproduce

```
python3 verify.py > results.txt
```

The program needs Python 3.9 or later, `ortools` (CP-SAT) and nauty (`nauty-geng` or `geng` on the `PATH`). It uses one core. The output of our run, made with `--cpsat-max 8 --cpsat-time 600`, is in `results.txt`. The program builds every token graph from the definition (vertices are $k$-subsets of $\{0, \dots, n\}$, adjacent when the symmetric difference is $\{0, i\}$). It checks four things.

1. The exact $\gamma(F_3(S_n))$ and $i(F_3(S_n))$, by CP-SAT, for $3 \le n \le 7$, where it proves optimality. At $n = 8$ it finds sets of size $18$ but does not prove optimality within 600 s.
2. Lemma 2, for every graph with at most $9$ vertices (all $288{,}266$ isomorphism classes for $n \le 9$) and every vertex $v$. It also checks the bounds $\Phi \le \Delta(n+1-\Delta) \le \lfloor (n+1)^2/4 \rfloor$.
3. The book sets for $3 \le n \le 30$: dominating, independent, and of the formula size.
4. The four-token construction for $n = 9, 10, 11, 12, 21, 22, 27, 39$. It finds all complete 4-sets by brute force and compares them with the list in Step 1. It also checks that $H^\ast$ is well-covered, that $D$ is independent and dominating in $F_4(S_n)$, and that $D$ has the stated size.

## Prior work

- E. Acosta Troncoso, C. Hernández-Cruz, A. L. Trujillo-Negrete, "Token graphs of stars", [arXiv:2611.11191](https://arxiv.org/abs/2611.11191) (2026). The source of Conjecture 7.2.
- T. Kalinowski, U. Leck, "Independent domination in the graph defined by two consecutive levels of the $n$-cube", Discrete Appl. Math. 357 (2024) 161–172, [doi:10.1016/j.dam.2024.05.028](https://doi.org/10.1016/j.dam.2024.05.028), [arXiv:2311.05327](https://arxiv.org/abs/2311.05327). Theorem 1 is Conjecture 7.2; Theorem 2 classifies the optimal sets; Theorem 3 gives $i(G_{k+1,k})$ upper bounds.
- M. Grüttmüller, S. Hartmann, T. Kalinowski, U. Leck, I. T. Roberts, "Maximal flat antichains of minimum weight", Electron. J. Combin. 16 (2009) R69. This is the independent case.
- L. Badakhshian, G. O. H. Katona, Zs. Tuza, "The domination number of the graph defined by two levels of the $n$-cube", Discrete Appl. Math. 266 (2019) 30–37, [doi:10.1016/j.dam.2019.02.006](https://doi.org/10.1016/j.dam.2019.02.006). It gives the book construction and conjectures its optimality.
- J. Balogh, G. O. H. Katona, W. Linz, Zs. Tuza, "The domination number of the graph defined by two levels of the $n$-cube, II", European J. Combin. 91 (2021) 103201, [arXiv:1910.10876](https://arxiv.org/abs/1910.10876). It proves the asymptotic version for $G_{3,2}$. Its Theorem 5.1 is the Turán-density lower bound for $\gamma$. Proposition 5.3 gives $\gamma(G_{4,3}) \le (\frac{17}{27}+o(1))\binom{n}{3}$, and Conjecture 5.5 says this is tight. Its Conjecture 5.6 contains Conjecture 7.3 of the source paper.
- D. Gerbner, B. Keszegh, N. Lemons, C. Palmer, D. Pálvölgyi, B. Patkós, "Saturating Sperner families", Graphs Combin. 29 (2013) 1355–1364, [arXiv:1105.4453](https://arxiv.org/abs/1105.4453). Theorem 14 gives the bounds for independent domination in $G_{l+1,l}$ that reappear in Theorem 1.2 of the source paper.

For Lemma 2 in the vertex-local form above, and for the independent construction of Section 4, we found no earlier source. We searched the six papers above and the work of Griggs, Kalinowski, Leck, Roberts and Schmitz on flat maximal antichains ([arXiv:2106.02226](https://arxiv.org/abs/2106.02226), [arXiv:2302.07062](https://arxiv.org/abs/2302.07062), [arXiv:1704.00067](https://arxiv.org/abs/1704.00067)), plus web searches. The search was not exhaustive. Lemma 2 is close in spirit to the maximum-degree proof of Mantel's theorem.

## Status

- Not peer reviewed.
- Section 2 is a literature finding: the statement of Conjecture 7.2 is a published theorem.
- Section 3 is a new proof of that known theorem. It was checked by hand and by computer: Lemma 2 on all graphs with at most 9 vertices, and exact domination numbers for $n \le 7$ (see `results.txt`).
- Section 4 was checked by hand and by computer for $n \in \{9, 10, 11, 12, 21, 22, 27, 39\}$ in the token graph itself.
- Prepared with assistance from Claude (Anthropic). Corrections are welcome.
