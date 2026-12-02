# Remoteness-minimising trees with a given segment sequence: the threshold in the number of segments

This note concerns Conjecture 4.4 of

> I. Allie, B. Du Preez, Z. Hefty, S. Mafunda, *Proximity and Remoteness in Trees with given Segment Sequence*, [arXiv:2611.27685](https://arxiv.org/abs/2611.27685) (v1, 20 Nov 2026).

> **Conjecture 4.4.** Let $D = (\ell_ {1}, \ell_ {2}, \dots, \ell_ {k})$ be a segment sequence. Then the $D$-tree with minimum remoteness is starlike or a $(\Delta, 2)\text{-}D\text{-tree}$.

## Summary

The conjecture is false, and **the refutation is not ours**. It was refuted publicly before this note was written:

- [s66lem/conjectures](https://github.com/s66lem/conjectures/tree/main/results/allie-dupreez-hefty-mafunda-remoteness), first committed on 24 Nov 2026 (US Central time; 25 Nov 2026 UTC), with a hand proof, a Lean 4 formalisation and a Zenodo preprint;
- [study8677/obscure-conjectures](https://github.com/study8677/obscure-conjectures/tree/main/remoteness-minimizing-segment-trees), committed on 29 Nov 2026, with three counterexamples formalised in Lean 4.

Both contain counterexamples with exactly 8 segments. A benchmark readout of 28 to 29 Nov 2026 also lists computer-found counterexamples. Section "Prior work" below says exactly what each source contains.

What this note adds is the exact threshold in the number $k$ of segments:

- **Theorem C.** If $3 \le k \le 7$, then for every segment sequence $D$ with $k$ entries, every remoteness-minimising $D$-tree is starlike or has exactly two branch vertices (so the conjecture holds, even in the form "every minimiser").
- **Theorem B.** For every $k \ge 8$ there is a segment sequence $D$ with $k$ entries such that no remoteness-minimising $D$-tree is starlike or has two branch vertices.

We did not find either statement in the earlier write-ups or anywhere else. The proofs are short and use two lemmas: a formula for the transmission of a leaf (Lemma 1; the same formula appears in both earlier write-ups) and an exact criterion for when the paper's "starring" operation lowers the remoteness (Lemma 2, which contains the paper's Lemma 4.1). Theorem B is built on one explicit 8-segment counterexample (Theorem A), proved by hand below. 8-segment counterexamples were already known (see "Prior work"); Theorem A is included because the family in Theorem B is built from it.

All statements were also checked by computer with the program in this folder (see "Reproduce" and "Status").

## Definitions (from the paper)

All trees are finite. A *leaf* is a vertex of degree 1 and a *branch vertex* is a vertex of degree at least 3. A *segment* of a tree is a maximal path whose internal vertices have degree 2 and whose end-vertices are leaves or branch vertices; its *length* is its number of edges. A segment is *pendant* if one of its ends is a leaf, and *internal* otherwise. The *segment sequence* of $T$ is the non-increasing sequence of the lengths of all its segments, and $T$ is a $D$-tree if its segment sequence is $D$. A tree with $h$ branch vertices and maximum degree $\Delta$ is a $(\Delta, h)$-tree; it is *starlike* if $h = 1$. For a given $D$ the starlike $D$-tree is unique.

The *transmission* of a vertex is $\sigma(v) = \sum_ {u} d(v, u)$, and the *remoteness* is $\rho(T) = \max_ {v} \sigma(v)/(n-1)$, where $n$ is the order. Every $D$-tree has order $n = 1 + \sum_ {i} \ell_ {i}$, so minimising $\rho$ over $D$-trees is the same as minimising the maximum transmission. By Observation 2.7 of the paper, the maximum transmission is attained at a leaf.

A path is the only tree with one segment, no tree has exactly two segments, and every multiset of $k \ge 3$ positive integers is the segment sequence of a starlike tree. Which segments are internal is not determined by $D$: a $D$-tree is a series-reduced tree (no vertices of degree 2) with $k$ edges, together with an assignment of the entries of $D$ to its edges.

**Counting.** A tree with $h \ge 1$ branch vertices has $k \ge 2h + 1$ segments, with equality exactly when every branch vertex has degree 3. Indeed, if the series-reduced tree has $L$ leaves, it has $k = h + L - 1$ edges, and $2k = L + \sum \deg(b) \ge L + 3h$ gives $L \ge h + 2$.

## Notation

Fix a $D$-tree $T$ with at least one branch vertex. Put

$$N = n - 1 = \sum_ {i} \ell_ {i}, \qquad Q = \sum_ {i} \frac{\ell_ {i}(\ell_ {i}+1)}{2}, \qquad \varphi(x) = x(N - x).$$

For a branch vertex $b$ and a segment $e$, let $d(b, e)$ be the distance from $b$ to the nearer end-vertex of $e$, and let $W(b) = \sum_ {e} \ell_ {e} \, d(b, e)$. Note that $Q$ depends only on $D$.

For three branch vertices on a path we write $P(A_ {1}; s_ {1}; A_ {2}; s_ {2}; A_ {3})$ for the tree with internal segments of lengths $s_ {1}$ (between $u_ {1}$ and $u_ {2}$) and $s_ {2}$ (between $u_ {2}$ and $u_ {3}$) and with the multiset $A_ {i}$ of pendant segment lengths at $u_ {i}$. We write $\alpha_ {i}$ for the sum of $A_ {i}$. Double stars are written $A \,\text{--}\, s \,\text{--}\, B$ in the same way.

## Lemma 1 (transmission of a leaf)

(a) For every branch vertex $b$, $\sigma(b) = Q + W(b)$.

(b) If $a$ is the leaf of a pendant segment of length $p$ whose other end is $b$, then $\sigma(a) = \sigma(b) + \varphi(p) = Q + W(b) + \varphi(p)$.

(c) Consequently $N \rho(T) = Q + R(T)$, where $R(T)$ is the maximum of $W(b) + \varphi(p)$ over all pendant segments (with length $p$ and branch end $b$).

*Proof.* (a) Orient each segment $e$ away from $b$. Every vertex $v \ne b$ belongs to exactly one segment as a vertex other than that segment's end nearest to $b$ (namely the segment containing the first edge of the path from $v$ to $b$). The $\ell_ {e}$ such vertices of $e$ are at distances $d(b,e) + 1, \dots, d(b,e) + \ell_ {e}$ from $b$, which sum to $\ell_ {e} d(b, e) + \ell_ {e}(\ell_ {e}+1)/2$. Summing over $e$ gives the claim.

(b) The $N - p$ vertices off the pendant path are each exactly $p$ farther from $a$ than from $b$. The $p + 1$ vertices of the path have distance sum $p(p+1)/2$ both from $a$ and from $b$. Hence $\sigma(a) = \sigma(b) + p(N - p)$.

(c) follows from (b) and Observation 2.7 of the paper. $\square$

We call $E = W(b) + \varphi(p)$ the *excess* of the leaf. Lemma 1 gives the excesses of the trees we need.

- Starlike tree: the leaf of a segment of length $p$ has $E = \varphi(p)$.
- Double star $A \,\text{--}\, s \,\text{--}\, B$: a leaf of $p \in A$ has $E = s \cdot \Sigma B + \varphi(p)$, and a leaf of $p \in B$ has $E = s \cdot \Sigma A + \varphi(p)$.
- Three branch vertices $P(A_ {1}; s_ {1}; A_ {2}; s_ {2}; A_ {3})$, for a leaf of a pendant segment of length $p$:
  - at $u_ {1}$: $E = s_ {1}(\alpha_ {2} + s_ {2} + \alpha_ {3}) + s_ {2} \alpha_ {3} + \varphi(p)$;
  - at $u_ {2}$: $E = s_ {1} \alpha_ {1} + s_ {2} \alpha_ {3} + \varphi(p)$;
  - at $u_ {3}$: $E = s_ {2}(\alpha_ {2} + s_ {1} + \alpha_ {1}) + s_ {1} \alpha_ {1} + \varphi(p)$.

**Scaling.** Every excess is a homogeneous quadratic polynomial in the segment lengths (note that $N$ is linear in them), and $Q$ is the same for all $D$-trees. Multiplying all lengths by an integer $\lambda \ge 1$ maps $D$-trees bijectively onto $\lambda D$-trees and multiplies all excesses by $\lambda^2$. So if $D$ is a counterexample, then so is $\lambda D$ (this is also observed in both earlier write-ups).

## Theorem A (a counterexample with 8 segments)

Let $D^{\ast} = (622, 399, 47, 13, 13, 1, 1, 1)$, so $n = 1098$, $N = 1097$ and $Q = 274866$. Let

$$T^{\ast} = P(\lbrace 13, 13 \rbrace;\ 622;\ \lbrace 47 \rbrace;\ 399;\ \lbrace 1, 1, 1 \rbrace),$$

a tree with three branch vertices of degrees 3, 3, 4. Then the maximum transmission of $T^{\ast}$ is $569439$, while every $D^{\ast}$-tree with at most two branch vertices has maximum transmission at least $569540$. Hence no remoteness-minimising $D^{\ast}$-tree is starlike or has two branch vertices.

*Proof.* We have $\varphi(1) = 1096$, $\varphi(13) = 14092$, $\varphi(47) = 49350$, $\varphi(399) = 278502$ and $\varphi(622) = 295450$.

In $T^{\ast}$ we have $\alpha_ {1} = 26$, $\alpha_ {2} = 47$, $\alpha_ {3} = 3$, and the excesses are

- at $u_ {1}$: $622 \cdot 449 + 399 \cdot 3 + 14092 = 294567$;
- at $u_ {2}$: $622 \cdot 26 + 399 \cdot 3 + 49350 = 66719$;
- at $u_ {3}$: $399 \cdot 695 + 622 \cdot 26 + 1096 = 294573$.

So $R(T^{\ast}) = 294573$ and the maximum transmission is $Q + 294573 = 569439$.

Now let $X$ be a $D^{\ast}$-tree with at most two branch vertices. It has at least one branch vertex, since $k = 8$. If $X$ is starlike, or has two branch vertices and its internal segment is not the one of length 622, then the segment of length 622 is pendant and its leaf has $E \ge \varphi(622) = 295450$.

Otherwise $X$ is a double star whose internal segment has length 622. Each end of that segment has degree at least 3, so the other seven segments $\lbrace 399, 47, 13, 13, 1, 1, 1 \rbrace$, of total length 475, are split into two sides with at least two segments each. Let $S$ be the side not containing 399 and $x = \Sigma S$. Suppose that every excess of $X$ is at most $294673$.

- The leaf of 399 has $E = 622x + 278502 \le 294673$, so $x \le 25$.
- If $47 \in S$, then $x \ge 48$, which is impossible.
- If $13 \in S$, the leaf of that 13 has $E = 622(475 - x) + 14092 \le 294673$, so $x \ge 24$. But a sub-multiset of $\lbrace 13, 13, 1, 1, 1 \rbrace$ with at least two elements, one of them 13, has sum in $\lbrace 14, 15, 16, 26, 27, 28, 29 \rbrace$, which misses $\lbrace 24, 25 \rbrace$.
- Otherwise $S \subseteq \lbrace 1, 1, 1 \rbrace$, and a leaf of a 1 in $S$ has $E = 622(475 - x) + 1096 \le 294673$, so $x \ge 4 > 3$, which is impossible.

So $R(X) \ge 294674$, and the maximum transmission of $X$ is at least $Q + 294674 = 569540$. Equality holds for $S = \lbrace 13, 13 \rbrace$. $\square$

By computer (see "Status"), $T^{\ast}$ is in fact the unique remoteness-minimising $D^{\ast}$-tree. By the counting remark, $D^{\ast}$-trees have at most three branch vertices.

## Theorem B (counterexamples for every number of segments k ≥ 8)

For integers $m \ge 0$ and $\lambda \ge 1$ let

$$D(\lambda, m) = (622\lambda,\ 399\lambda,\ 47\lambda,\ 13\lambda,\ 13\lambda,\ \lambda,\ \lambda,\ \lambda,\ 1^{m}),$$

which has $k = 8 + m$ entries, and let

$$T' = P(\lbrace 13\lambda, 13\lambda \rbrace;\ 622\lambda;\ \lbrace 47\lambda \rbrace \cup \lbrace 1^{m} \rbrace;\ 399\lambda;\ \lbrace \lambda, \lambda, \lambda \rbrace).$$

If $101\lambda > 635m$ (for example $\lambda = 1$ when $m = 0$, and $\lambda = 7m$ when $m \ge 1$), then $T'$ has strictly smaller remoteness than every $D(\lambda, m)$-tree with at most two branch vertices. In particular, for every $k \ge 8$ there is a segment sequence with $k$ entries for which the conjecture fails.

*Proof.* Here $N' = 1097\lambda + m$ and $\varphi'(x) = x(N' - x)$. In $T'$ we have $\alpha_ {1} = 26\lambda$, $\alpha_ {2} = 47\lambda + m$ and $\alpha_ {3} = 3\lambda$; the middle branch vertex has degree $3 + m$. By Lemma 1 the excesses of $T'$ are

- at $u_ {1}$: $622\lambda(449\lambda + m) + 1197\lambda^2 + 13\lambda(1084\lambda + m) = 294567\lambda^2 + 635\lambda m$;
- at $u_ {3}$: $399\lambda(695\lambda + m) + 16172\lambda^2 + \lambda(1096\lambda + m) = 294573\lambda^2 + 400\lambda m$;
- at $u_ {2}$: $17369\lambda^2 + \varphi'(47\lambda) = 66719\lambda^2 + 47\lambda m$ for the leaf of $47\lambda$, and $17369\lambda^2 + 1097\lambda + m - 1$ for a unit leaf.

All of these are at most $294573\lambda^2 + 635\lambda m$, so $R(T') \le 294573\lambda^2 + 635\lambda m$.

Call the eight entries $622\lambda, \dots, \lambda$ the *scaled* segments and the $m$ entries equal to 1 the *unit* segments. Let $X$ be a $D(\lambda, m)$-tree with at most two branch vertices.

- If the segment of length $622\lambda$ is pendant, its leaf has $E \ge \varphi'(622\lambda) = 622\lambda(475\lambda + m) \ge 295450\lambda^2$.
- Otherwise $X$ is a double star $A \,\text{--}\, 622\lambda \,\text{--}\, B$. Let $A_ {0}$ and $B_ {0}$ be the multisets of scaled segments in $A$ and $B$, divided by $\lambda$; together they form $\lbrace 399, 47, 13, 13, 1, 1, 1 \rbrace$. For $q\lambda \in A$ with $q \in A_ {0}$, the leaf has

$$E = 622\lambda \cdot \Sigma B + q\lambda(N' - q\lambda) \ \ge\ \lambda^2 \left( 622 \cdot \Sigma B_ {0} + q(1097 - q) \right),$$

because $\Sigma B \ge \lambda \Sigma B_ {0}$ and $N' - q\lambda \ge (1097 - q)\lambda$. In words: unit segments can only increase these excesses. The same holds with $A$ and $B$ exchanged.
  - If $\lvert A_ {0} \rvert \ge 2$ and $\lvert B_ {0} \rvert \ge 2$, then $A_ {0} \,\text{--}\, 622 \,\text{--}\, B_ {0}$ is a double star with segment sequence $D^{\ast}$. The proof of Theorem A bounded its maximum excess using only leaves of its own segments, so some scaled leaf of $X$ has $E \ge 294674\lambda^2$.
  - If $A_ {0} = \emptyset$, then $A$ consists of unit segments, and a unit leaf in $A$ has $E \ge 622\lambda \cdot 475\lambda = 295450\lambda^2$.
  - If $A_ {0} = \lbrace q \rbrace$, then the leaf of $q\lambda$ has $E \ge \lambda^2 \left( 622(475 - q) + q(1097 - q) \right)$, which equals $325774\lambda^2$, $315566\lambda^2$, $301456\lambda^2$, $295924\lambda^2$ for $q = 399, 47, 13, 1$.
  - The cases with $B_ {0}$ empty or a singleton are symmetric.

So $R(X) \ge 294674\lambda^2$ in all cases. Since $294674\lambda^2 > 294573\lambda^2 + 635\lambda m$ exactly when $101\lambda > 635m$, the theorem follows. For $k \ge 8$ take $m = k - 8$ and $\lambda = \max(1, 7m)$. $\square$

The condition $101\lambda > 635m$ is sufficient, not necessary: by computer, the smallest $\lambda$ for which $T'$ beats every tree with at most two branch vertices is $6$, $12$, $17$ for $m = 1, 2, 3$, while the condition asks for $\lambda \ge 7, 13, 19$ (see `results.txt`, part 3). Below those values $T'$ itself is not better; other trees with three branch vertices were not examined there.

## Lemma 2 (when starring an internal segment lowers the remoteness)

The paper's *starring* operation on an internal segment $g$ with ends $u$ and $w$ removes $g$, identifies $u$ and $w$ to a single vertex $x$, and attaches at $x$ a pendant segment of the same length as $g$. It preserves the segment sequence and lowers the number of branch vertices by one.

Let $g$ have length $s$. Removing the internal vertices and edges of $g$ leaves two components $U \ni u$ and $W \ni w$; let $\mu_ {u} = \lvert U \rvert - 1$ and $\mu_ {w} = \lvert W \rvert - 1$, so $\mu_ {u} + \mu_ {w} + s = N$. Let $T'$ be the tree obtained by starring $g$, and let $z$ be the new leaf. Then:

1. every vertex of $U$ other than $u$ has its transmission lowered by exactly $s \mu_ {w}$, every vertex of $W$ other than $w$ by exactly $s \mu_ {u}$, and $\sigma_ {T'}(x) = \sigma(u) - s\mu_ {w} = \sigma(w) - s\mu_ {u}$;
2. $\sigma_ {T'}(z) = \sigma(u) + s\mu_ {u} = \sigma(w) + s\mu_ {w}$;
3. $\rho(T') < \rho(T)$ if and only if $\sigma(u) + s\mu_ {u} < \max_ {v} \sigma(v)$.

In particular, if every segment at $u$ other than $g$ is pendant, these pendant segments have total length $\alpha$ and the longest has length $p$, and $s\alpha < p(N - p)$, then starring $g$ strictly lowers the remoteness.

*Proof.* Let $y \in U$, at distance $t$ from $u$. In $T$, the $s - 1$ internal vertices of $g$ and the vertex $w$ are at distances $t + 1, \dots, t + s$ from $y$, and every vertex of $W \setminus \lbrace w \rbrace$ is at distance $t + s + d(w, \cdot)$. In $T'$ the new pendant path has $s$ vertices besides $x$, at distances $t + 1, \dots, t + s$ from $y$, and every vertex of $W \setminus \lbrace w \rbrace$ is at distance $t + d(w, \cdot)$. Distances inside $U$ do not change ($x$ takes the place of $u$). So the transmission of $y$ (including $y = u$, which becomes $x$) drops by exactly $s \mu_ {w}$. The other side is symmetric. This proves 1.

By Lemma 1(b) in $T'$, $\sigma_ {T'}(z) = \sigma_ {T'}(x) + s(N - s) = \sigma(u) - s\mu_ {w} + s(\mu_ {u} + \mu_ {w}) = \sigma(u) + s\mu_ {u}$, and symmetrically for $w$. This proves 2.

The leaves of $T'$ are $z$ and the leaves of $T$, and the maximum transmission of $T'$ is attained at a leaf. Since $u$ and $w$ have degree at least 3, $\mu_ {u}, \mu_ {w} \ge 2$, so every leaf of $T$ strictly loses transmission. Hence the maximum transmission of $T'$ is below that of $T$ if and only if $\sigma_ {T'}(z)$ is. This proves 3.

For the last statement, $\mu_ {u} = \alpha$, and the leaf of the longest pendant segment at $u$ has transmission $\sigma(u) + p(N - p) > \sigma(u) + s\alpha$ by Lemma 1(b). $\square$

Statement 3 contains the paper's Lemma 4.1. Suppose a pendant segment of length $p \ge s$ ends at $u$. Its $p$ non-branch vertices lie in $U$, and $u$ has a third neighbour, so $\mu_ {u} = p + r$ with $r \ge 1$, and $N - p = s + r + \mu_ {w}$. Since $s \le p$ and $\mu_ {w} > 0$, we get $s\mu_ {u} = s(p + r) < p(s + r + \mu_ {w}) = p(N - p)$, so $\sigma(u) + s\mu_ {u}$ is below the transmission $\sigma(u) + p(N - p)$ of the leaf of that segment, and starring $g$ lowers the remoteness.

## Theorem C (the conjecture holds for at most 7 segments)

Let $D$ have $k$ entries with $3 \le k \le 7$. Then every remoteness-minimising $D$-tree is starlike or has exactly two branch vertices.

*Proof.* A $D$-tree has $h \ge 1$ branch vertices, and $k \ge 2h + 1$. So $h \le 2$ when $k \le 6$, and it remains to treat $k = 7$ and $h = 3$. Then $k = 2h + 1$, so all three branch vertices have degree 3 and the tree is

$$T = P(\lbrace a, b \rbrace;\ s_ {1};\ \lbrace c \rbrace;\ s_ {2};\ \lbrace d, e \rbrace).$$

By symmetry we may assume $s_ {2} \le s_ {1}$ and $e \le d$. Then

$$N - d = s_ {1} + s_ {2} + a + b + c + e \ \ge\ 2s_ {2} + 4,$$

so $s_ {2}(d + e) \le 2 s_ {2} d < d(N - d)$. By Lemma 2 (last statement, at $u_ {3}$ with $g$ the segment of length $s_ {2}$), starring that segment gives a $D$-tree with two branch vertices and strictly smaller remoteness. So no tree with three branch vertices is a minimiser. $\square$

Together, Theorems B and C show that the conjecture holds for every $D$ with at most 7 entries (and at least 3), and that for every $k \ge 8$ it fails for some $D$ with $k$ entries.

## Further examples

Each row gives a tree with three branch vertices whose maximum transmission $M(T)$ is strictly below the smallest maximum transmission $M_ {\le 2}$ over all $D$-trees with at most two branch vertices (the starlike tree and every double star). All values were computed by breadth-first search on explicitly built trees (`results.txt`, part 2). In the tree column, `A1 -s1- A2 -s2- A3` stands for $P(A_ {1}; s_ {1}; A_ {2}; s_ {2}; A_ {3})$.

| $k$ | $n$ | $D$ | tree with three branch vertices | $M(T)$ | $M_ {\le 2}$ | source |
|---:|---:|---|---|---:|---:|---|
| 8 | 580 | `(336,193,27,10^2,1^3)` | `{10,10} -336- {27} -193- {1,1,1}` | 157045 | 157046 | [study8677](https://github.com/study8677/obscure-conjectures/tree/main/remoteness-minimizing-segment-trees) |
| 9 | 269 | `(163,67,14,10^2,1^4)` | `{10,10} -163- {14} -67- {1,1,1,1}` | 32589 | 32590 | this note |
| 9 | 347 | `(200,93,23,13^2,1^4)` | `{13,13} -200- {23} -93- {1,1,1,1}` | 53635 | 53662 | this note |
| 10 | 173 | `(72,43,32,7^3,1^4)` | `{7,7,7} -72- {32} -43- {1,1,1,1}` | 11248 | 11249 | this note |
| 11 | 136 | `(56,27,23,8^3,1^5)` | `{8,8,8} -56- {23} -27- {1,1,1,1,1}` | 6622 | 6623 | this note |
| 12 | 126 | `(52,21,19,9^3,1^6)` | `{9,9,9} -52- {19} -21- {1,1,1,1,1,1}` | 5526 | 5528 | this note |
| 13 | 125 | `(50,21,10^2,9^3,1^6)` | `{9,9,9} -50- {10,10} -21- {1,1,1,1,1,1}` | 5268 | 5270 | study8677 |
| 14 | 139 | `(61,19,17,11^3,1^8)` | `{11,11,11} -61- {17} -19- {1,1,1,1,1,1,1,1}` | 6699 | 6704 | this note |
| 15 | 147 | `(65,19,17,12^3,1^9)` | `{12,12,12} -65- {17} -19- {1,1,1,1,1,1,1,1,1}` | 7458 | 7459 | this note |
| 16 | 157 | `(71,19,17,13^3,1^10)` | `{13,13,13} -71- {17} -19- {1,1,1,1,1,1,1,1,1,1}` | 8519 | 8520 | this note |
| 17 | 169 | `(77,20,18,14^3,1^11)` | `{14,14,14} -77- {18} -20- {1,1,1,1,1,1,1,1,1,1,1}` | 9864 | 9870 | this note |
| 13 | 507 | `(315,116,25,21^2,1^8)` | `{21,21} -315- {25} -116- {1,1,1,1,1,1,1,1}` | 115399 | 115501 | [s66lem](https://github.com/s66lem/conjectures/tree/main/results/allie-dupreez-hefty-mafunda-remoteness) |
| 8 | 8918 | `(5111,3694,79,15^2,1^3)` | `{15,15} -5111- {79} -3694- {1,1,1}` | 39336710 | 39337833 | s66lem |
| 10 | 211 | `(127,42,12^3,1^5)` | `{12,12} -127- {12} -42- {1,1,1,1,1}` | 19373 | 19374 | study8677 |
| 8 | 3042 | `(1832,1084,74,24^2,1^3)` | `{24,24} -1832- {74} -1084- {1,1,1}` | 4479588 | 4479800 | tangle-network (sequence); tree ours |
| 9 | 759 | `(467,253,11,8^3,1^3)` | `{8,8} -467- {11,8} -253- {1,1,1}` | 276821 | 276823 | tangle-network (sequence); tree ours |

The first eleven rows are the examples found while preparing this note (two of them coincide with earlier examples, as marked); the last five are earlier public examples, re-checked here. The trees for the two tangle-network sequences are not given in that source; the ones shown were found and checked by us. We make no claim that any example is smallest.

## Reproduce

```
python3 verify.py > results.txt      # about 10 minutes on one core
python3 verify.py --quick            # smoke test, under two minutes
```

Requirements: Python 3 with `networkx`, and `gentreeg` from nauty (Debian/Ubuntu package `nauty`, binary `nauty-gentreeg`; set the environment variable `GENTREEG` to use another path). The program builds every tree explicitly, reads its segment sequence and number of branch vertices back from the graph, and computes transmissions by breadth-first search; it uses no closed formula for transmissions. Its output from our run is `results.txt`.

The program does the following.

- Part 0: the worked example of the paper (see the remark below).
- Part 1: Theorem A, including an exhaustive enumeration of all $D^{\ast}$-trees: all 5 series-reduced trees with 8 edges from `gentreeg` and all 3360 distinct assignments of $D^{\ast}$ to their edges (16800 labelled trees), with an isomorphism test on the minimisers.
- Part 2: the table above, and the earlier public examples.
- Part 3: Theorem B for $m = 0, 1, 2, 3$ and a range of $\lambda$ at and below the threshold.
- Part 4: Theorem C for every multiset of 7 positive integers with sum at most 30, and for a random sample with larger entries.
- Part 5: Lemma 1, Lemma 2 (all three statements and the corollary), the paper's Lemma 4.1, Observation 2.7 and $k \ge 2h + 1$, on all trees with at most 14 vertices.
- Part 6: all trees with at most 19 vertices, grouped by segment sequence: no segment sequence has a remoteness minimiser with three or more branch vertices.

## Remark on the paper

In Section 4 the paper considers $D = (10, 1, 1, 1, 1)$ and reports the values 79 (two branch vertices) and 85 (starlike), written as remotenesses. These are the maximum transmissions (not the average distances) of the corresponding trees for $D = (9, 1, 1, 1, 1)$. For $D = (10, 1, 1, 1, 1)$ the maximum transmissions are 92 and 99. The conclusion drawn there (the tree with two branch vertices is better) is unaffected.

## Prior work

- **s66lem/conjectures**, directory [`results/allie-dupreez-hefty-mafunda-remoteness`](https://github.com/s66lem/conjectures/tree/main/results/allie-dupreez-hefty-mafunda-remoteness) (author Salem Levinstein; commits of 24 Nov 2026, 19:49 to 21:52 US Central time, i.e. 25 Nov 2026 UTC; Zenodo DOI [10.5281/zenodo.24519729](https://doi.org/10.5281/zenodo.24519729)). It proves by hand, and formalises in Lean 4, that $D = (315, 116, 25, 21, 21, 1^{8})$ ($k = 13$, $n = 507$) is a counterexample, with the scaled family $tD$. It also gives the 8-segment counterexample $(5111, 3694, 79, 15, 15, 1, 1, 1)$ ($n = 8918$), checked by computer, and notes that $k = 8$ forces at most three branch vertices because $k \ge 2h + 1$. It contains the leaf formula of Lemma 1. It does not state that the conjecture holds for $k \le 7$, and it does not give counterexamples for every $k \ge 8$.
- **study8677/obscure-conjectures**, directory [`remoteness-minimizing-segment-trees`](https://github.com/study8677/obscure-conjectures/tree/main/remoteness-minimizing-segment-trees) (commit of 29 Nov 2026). It formalises in Lean 4 three counterexamples: $(50, 21, 10, 10, 9, 9, 9, 1^{6})$ ($k = 13$, $n = 125$, with a hand proof), $(127, 42, 12, 12, 12, 1^{5})$ ($k = 10$, $n = 211$) and the 8-segment $(336, 193, 27, 10, 10, 1, 1, 1)$ ($n = 580$). It contains the three-branch leaf formulas of Lemma 1, and proves that no tree with exactly three branch vertices is a counterexample for the family $(L_ {1}, L_ {2}, \ell, \dots, \ell)$ tested in the paper. It does not state that the conjecture holds for $k \le 7$, and it does not give counterexamples for every $k \ge 8$.
- We also found the benchmark readout [tangle-network/agent-eval, `benchmarks/claim-screen/2026-11-29`](https://github.com/tangle-network/agent-eval/tree/main/benchmarks/claim-screen/2026-11-29) (28 to 29 Nov 2026), which lists three computer-found counterexamples, $(467, 253, 11, 8, 8, 8, 1, 1, 1)$, $(291, 260, 72, 67, 6, 6, 6, 6, 6, 1, 1, 1)$ and the 8-segment $(1832, 1084, 74, 24, 24, 1, 1, 1)$, and an exhaustive search with no counterexample among all $D$ with at most 9 entries, each at most 12. It gives no proofs.
- We found no follow-up on arXiv and no new version of arXiv:2611.27685 (checked 2 Dec 2026).

## Status

This note has not been peer reviewed. The proofs above are complete as far as we can tell, and every numerical claim was checked by the program in this folder (`results.txt`):

- Theorem A, including that $T^{\ast}$ is the unique minimiser among all 16800 labelled $D^{\ast}$-trees;
- the table above, and the counterexamples of the earlier write-ups (we did not check their Lean code);
- Theorem B for $m = 0$ with $\lambda \le 3$, and for $m = 1, 2, 3$ with all $\lambda$ from below the computed threshold up to $7m$ (orders up to 23041);
- Theorem C for all 3417 multisets of 7 positive integers with sum at most 30 and for 150 random 7-entry sequences with entries up to 900;
- Lemma 1 and Lemma 2 on all trees with at most 14 vertices;
- no counterexample among all trees with at most 19 vertices (for every segment sequence realised by such trees, no remoteness minimiser has three or more branch vertices).

Prepared with the assistance of Claude (Anthropic's AI model). Corrections are welcome.
