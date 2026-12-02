# Computer-free lemmas for backbite reconfiguration in Ore graphs

> **Status of the question.** Conjecture 7.8 of A. Kazazi ([arXiv:2610.05068](https://arxiv.org/abs/2610.05068)) states that minimum degree at least $`n/2`$ forces the backbite reconfiguration graph $`R(G)`$ to be connected. It has a computer-assisted proof, formalised in Lean 4, by Estereg ([math-results/kazazi-backbite-conjecture](https://github.com/Estereg/math-results/tree/main/kazazi-backbite-conjecture), 27–28 Nov 2026). That proof also covers the Ore form, in which $`d(x) + d(y) \ge n`$ is assumed only for distinct non-adjacent $`x, y`$. It has not been peer reviewed.
>
> We read its written part and found no gap. We also tested its key claims with our own code, which is not part of this folder. Its table of 88 chains (Theorem A) passed at vertex level on all 8,343,138 configurations that arise in connected graphs with at most 7 vertices, and on all 97,552 abstract configurations with at most 15 vertices (the count its own reviewer reports). Its edge-deletion step (Proposition 4) passed a simulation: we translated 2,000 random backbite walks in $`R(F + uv)`$ into walks in $`R(F)`$, for random edge-minimal Dirac and Ore graphs with 12 to 18 vertices, and all 257,567 resulting backbites were legal. There were no failures. We did not re-run its certificates or build its Lean project. **This note does not claim the conjecture.**
>
> **What this note offers** is proofs that use no computer:
>
> - A complete computer-free proof of the Reversal Lemma (Theorem 2) for Ore graphs. The statement is not ours. For minimum degree at least $`n/2`$ it is Estereg's "2-opt on paths" lemma, which is proved there by a machine certificate. Estereg's research report lists that lemma as the hardest of the 11 patterns that stand between their proof and a computer-free one. Theorem 2 settles this pattern by hand.
> - Computer-free proofs of reduction by a vertex (Theorem 4) and of the Domination Lemma (Theorem 5), under weaker hypotheses than the lifting lemmas of Garib and Çam. Theorem 5 is a special case of Estereg's Proposition 4.
> - Corollaries 6–8. Their conclusions now also follow from Estereg's theorem.
>
> Section 4 explains how these results relate to Estereg's proof, and [Prior work](#prior-work) credits all overlaps.

## Contents

1. [The question](#1-the-question)
2. [Definitions and conventions](#2-definitions-and-conventions)
3. [Results](#3-results)
4. [Relation to the Estereg proof](#4-relation-to-the-estereg-proof)
5. [Reproduce](#5-reproduce)
6. [Prior work](#prior-work)
7. [Status](#status)

## 1. The question

Let $`G`$ be a simple graph on $`n \ge 3`$ vertices. A *backbite* on a Hamiltonian path $`w_1 w_2 \cdots w_n`$ of $`G`$ picks an endpoint, say $`w_1`$, and an index $`k \ge 3`$ with $`w_1 w_k \in E(G)`$. It adds the edge $`w_1 w_k`$ and deletes the edge $`w_ {k-1} w_k`$. The result is the Hamiltonian path

```math
w_ {k-1} w_ {k-2} \cdots w_1 w_k w_ {k+1} \cdots w_n .
```

This is a Pósa rotation. Either endpoint may be used. The *reconfiguration graph* $`R(G)`$ has the Hamiltonian paths of $`G`$ as vertices, **a path and its reversal being the same vertex**, and two paths are adjacent when one backbite carries one to the other. A backbite is invertible (after the move above, the backbite at $`w_ {k-1}`$ with target $`w_k`$ restores the path), so $`R(G)`$ is an undirected graph.

Kazazi ([arXiv:2610.05068](https://arxiv.org/abs/2610.05068), v1, 4 Oct 2026) proves:

- **Theorem 1.1.** If $`G`$ contains the square of a Hamiltonian path as a spanning subgraph, then $`R(G)`$ is connected, with diameter $`O(n^2)`$.
- **Corollary 1.2.** Hence $`R(G)`$ is connected when $`\delta(G) \ge \lceil (2n-1)/3 \rceil`$ (by the Fan–Kierstead theorem), for certain circulants, and for $`G(n,p)`$ with $`p \ge c/\sqrt{n}`$.
- **Theorem 7.1.** For every $`n \ge 8`$ and $`1 \le m \le \lfloor n/2 \rfloor - 3`$ there is a graph on $`n`$ vertices with $`\kappa = \lambda = \delta = m`$ whose reconfiguration graph is disconnected, with at least $`(n-2m-4)!`$ components.

and states:

> **Conjecture 7.8.** Let $`G`$ be a graph on $`n`$ vertices with minimum degree at least $`n/2`$. Then the backbite reconfiguration graph $`R(G)`$ is connected, that is, any two Hamiltonian paths of $`G`$ can be reconfigured into one another by a sequence of backbite moves.

Between $`\lfloor n/2 \rfloor - 2`$ and $`\lceil (2n-1)/3 \rceil - 1`$ the paper proves nothing in either direction. Its main theorem cannot reach graphs without triangles, such as $`K_ {k,k}`$, which satisfies the degree condition. From minimum degree $`n/2`$ upwards, that gap is now closed by Estereg's computer-assisted proof (see the status box).

## 2. Definitions and conventions

- $`d(v)`$ is the degree of $`v`$ in $`G`$, $`N(v)`$ its neighbourhood, $`N[v] = N(v) \cup \lbrace v \rbrace`$. We write $`a \sim b`$ for adjacency.
- $`G`$ is **Ore** if $`d(a) + d(b) \ge n`$ for all distinct non-adjacent $`a, b`$. Minimum degree at least $`n/2`$ implies Ore. A **tight pair** is a non-adjacent pair with $`d(a) + d(b) = n`$.
- For a Hamiltonian path $`P`$ with endpoint $`u`$, $`\mathrm{bb}(u, v)`$ denotes the backbite at $`u`$ that adds the edge $`uv`$. It is legal when $`v`$ is neither $`u`$ nor the neighbour of $`u`$ on $`P`$, and $`uv \in E(G)`$.
- $`P \approx Q`$ means that $`P`$ and $`Q`$ lie in the same component of $`R(G)`$.
- $`S^{R}`$ is the reversal of a sequence $`S`$.
- **Rotations** (Kazazi, Section 2). If the endpoints $`x, y`$ of a Hamiltonian path $`P`$ are adjacent, then $`P = C - xy`$ for the Hamiltonian cycle $`C = P + xy`$, and $`\mathrm{bb}(x, y)`$ gives $`C - f`$ for the edge $`f`$ of $`C`$ next to $`xy`$ at $`y`$. Repeating moves the missing edge around $`C`$. So all paths $`C - f`$, for $`f \in E(C)`$, are $`\approx`$. We call them the paths of $`C`$, and say that two cycles are equivalent when their paths are.

Throughout Section 3, positions on a path $`s_1 s_2 \cdots s_n`$ are 1-based.

## 3. Results

Each result is followed by a note on earlier sources. By Estereg's theorem, $`R(G)`$ is connected for every Ore graph $`G`$. So every conclusion in this section that asserts connectivity of $`R(G)`$ is now known. What this section contributes is proofs that use no computer.

### Fact 1 (closing a path)

Let $`P = s_1 \cdots s_n`$ be a Hamiltonian path with $`s_1 \not\sim s_n`$ and $`d(s_1) + d(s_n) \ge n`$. Then there is an index $`i`$ with $`2 \le i \le n-2`$ such that $`s_1 \sim s_ {i+1}`$ and $`s_n \sim s_i`$ (a *crossing index*), and $`\mathrm{bb}(s_1, s_ {i+1})`$ turns $`P`$ into a path with adjacent endpoints.

*Proof.* The sets $`A = \lbrace i : s_1 \sim s_ {i+1} \rbrace`$ and $`B = \lbrace i : s_n \sim s_i \rbrace`$ are subsets of $`\lbrace 1, \dots, n-1 \rbrace`$ with $`\lvert A \rvert + \lvert B \rvert = d(s_1) + d(s_n) \ge n`$, so they meet. Since $`s_1 \not\sim s_n`$ we have $`1 \notin B`$ and $`n-1 \notin A`$, so a common index $`i`$ satisfies $`2 \le i \le n-2`$. The backbite $`\mathrm{bb}(s_1, s_ {i+1})`$ is legal ($`i+1 \ge 3`$) and gives $`s_i \cdots s_1 s_ {i+1} \cdots s_n`$, whose endpoints $`s_i, s_n`$ are adjacent. $`\square`$

This is the counting step of the classical proof of Ore's theorem. In an Ore graph every Hamiltonian path is therefore at most one backbite away from a path of a Hamiltonian cycle.

*Earlier sources.* Fact 1 is not new. It and the consequence just stated are Çam's Fact A (from 26 Nov 2026). The same count is in Garib's Lemma 1 and in the trureturing report. Estereg's crossing lemma extends it to any pair of vertices whose degrees sum to at least $`n`$ and to any ordering of the vertex set.

### Theorem 2 (Reversal Lemma)

Let $`G`$ be Ore. Let $`P = Z_1 Z_2 Z_3`$ and $`P^{\ast} = Z_1 Z_2^{R} Z_3`$ both be Hamiltonian paths of $`G`$, where $`Z_1`$ and $`Z_3`$ may be empty and $`Z_2`$ has at least two vertices. Then $`P \approx P^{\ast}`$.

Consequently, in an Ore graph the components of $`R(G)`$ coincide with the classes of the larger move set "reverse any subpath, provided the result is a Hamiltonian path" (2-opt moves on paths). A backbite is itself such a reversal, of a prefix or a suffix.

*Earlier sources.* The statement of Theorem 2 predates this note.

- For graphs with minimum degree at least $`n/2`$, and with $`Z_1`$ and $`Z_3`$ non-empty, it is Lemma 9.2 of Estereg's paper (27 Nov 2026), labelled there "2-opt on paths; certificate-proved". The special case in which $`Z_2`$ has two vertices is their Lemma 9.1 (adjacent transposition), which they prove by hand.
- For Ore graphs the statement also follows at once from Estereg's main theorem. Their Ore-mode certificates for (L2) (Theorem C) also cover it directly, again by computer.
- Estereg's paper gives short hand arguments for every case of Lemma 9.2 except one: the crossing pair lies inside the reversed block. That case is settled by a certificate of about fifty nodes, which applies their crossing lemma a second time, with both vertices of the pair equal to the first vertex of the path. That application needs the minimum-degree condition, not just Ore's. Of this part they write: "We do not consider that part human-readable."
- Our case (c4) below is exactly that case. The counting claim in (c4) and the tucking step replace the certificate, and they need only Ore's condition.
- Step (a) is Çam's Fact B and the cycle 2-opt move of Garib.

What we found no earlier source for is a computer-free proof of Theorem 2, in either the Dirac or the Ore setting.

*Proof.* Induction on $`\lvert Z_1 \rvert + \lvert Z_3 \rvert`$. Write $`Z_2 = z_1 \cdots z_r`$ with $`r \ge 2`$, and $`\alpha = z_1`$, $`\omega = z_r`$. When $`Z_1`$ is non-empty let $`p`$ and $`L`$ be its first and last vertices; when $`Z_3`$ is non-empty let $`R`$ and $`q`$ be its first and last vertices. Then $`L\alpha`$ and $`\omega R`$ are edges of $`P`$, and $`L\omega`$ and $`\alpha R`$ are edges of $`P^{\ast}`$.

*Base cases.* If $`Z_1`$ and $`Z_3`$ are both empty, $`P^{\ast}`$ is the reversal of $`P`$, which is the same vertex of $`R(G)`$. If $`Z_1`$ is empty and $`Z_3`$ is not, then $`P = \alpha \cdots \omega R \cdots q`$ and $`\mathrm{bb}(\alpha, R)`$ is legal ($`R`$ is in position $`r + 1 \ge 3`$ and $`\alpha R \in E(G)`$); it gives $`\omega \cdots \alpha R \cdots q = P^{\ast}`$. The case where $`Z_3`$ is empty and $`Z_1`$ is not is symmetric.

*Induction step:* $`Z_1`$ and $`Z_3`$ are non-empty. Write $`P = s_1 \cdots s_n`$ with $`Z_2 = s_a \cdots s_b`$, so $`2 \le a < b \le n-1`$, $`p = s_1`$, $`L = s_ {a-1}`$, $`R = s_ {b+1}`$, $`q = s_n`$.

**(a) Cycle 2-opt.** Let $`C`$ be a Hamiltonian cycle that contains $`L, z_1, \dots, z_r, R`$ consecutively, and let $`C^{\ast} = C - L\alpha - \omega R + L\omega + \alpha R`$, also a Hamiltonian cycle of $`G`$. Then $`C`$ and $`C^{\ast}`$ are equivalent. Indeed, $`C - L\alpha`$ is the path $`\alpha \cdots \omega R \cdots L`$. Since $`R \ne L`$, the backbite $`\mathrm{bb}(L, \omega)`$ is legal; it deletes $`\omega R`$ and gives $`R \cdots L \omega \cdots \alpha`$, which is $`C^{\ast} - \alpha R`$.

**(b)** If $`p \sim q`$, then $`P = C - pq`$ and $`P^{\ast} = C^{\ast} - pq`$ for $`C = P + pq`$, and (a) applies.

**(c)** Let $`p \not\sim q`$, so $`d(p) + d(q) \ge n`$. Call $`i`$ a crossing index of $`P`$ if $`p \sim s_ {i+1}`$ and $`q \sim s_i`$, and define crossing indices of $`P^{\ast}`$ in the same way. By Fact 1 they exist, and they lie in $`[2, n-2]`$. Crossing indices $`i \le a-2`$ or $`i \ge b+1`$ are the same for $`P`$ and $`P^{\ast}`$, because $`P`$ and $`P^{\ast}`$ agree outside positions $`a, \dots, b`$.

- **(c1)** There is a crossing index $`i \le a - 2`$ or $`i \ge b + 1`$. The edge $`s_i s_ {i+1}`$ lies outside $`Z_2`$ and belongs to both paths, and $`s_ {i+1}`$ has the same position in both. So $`\mathrm{bb}(p, s_ {i+1})`$ applied to $`P`$ and to $`P^{\ast}`$ gives paths of cycles $`C`$ and $`C^{\ast}`$ as in (a), and $`C`$ contains $`L, z_1, \dots, z_r, R`$ consecutively. Apply (a).
- **(c2)** $`q \sim L`$ and $`p \sim \alpha`$ (crossing index $`a - 1`$ of $`P`$). Then $`L \ne p`$, since $`q \not\sim p`$; so $`\alpha`$ is in position $`a \ge 3`$. On $`P`$, $`\mathrm{bb}(p, \alpha)`$ gives $`K = L \cdots p\, \alpha \cdots \omega\, R \cdots q`$, whose endpoints $`L, q`$ are adjacent. On $`P^{\ast} = p \cdots L\, \omega \cdots \alpha\, R \cdots q`$, the backbite $`\mathrm{bb}(q, L)`$ deletes $`L\omega`$ and gives $`p \cdots L\, q \cdots R\, \alpha \cdots \omega`$; then $`\mathrm{bb}(p, \alpha)`$ deletes $`R\alpha`$ and gives $`R \cdots q\, L \cdots p\, \alpha \cdots \omega`$. Both backbites are legal ($`n - r \ge 2`$ vertices precede $`\alpha`$ in the second one). The last path and $`K`$ are paths of the same Hamiltonian cycle $`L \cdots p\, \alpha \cdots \omega\, R \cdots q\, L`$, so $`P \approx P^{\ast}`$.
- **(c2′)** $`q \sim L`$ and $`p \sim \omega`$ (crossing index $`a - 1`$ of $`P^{\ast}`$): the same argument with $`P`$ and $`P^{\ast}`$ exchanged.
- **(c3), (c3′)** $`p \sim R`$ together with $`q \sim \omega`$ (crossing index $`b`$ of $`P`$), or with $`q \sim \alpha`$ (crossing index $`b`$ of $`P^{\ast}`$): apply (c2) or (c2′) to the reversed paths, in which $`q`$ plays the role of $`p`$ and $`R`$ the role of $`L`$.
- **(c4)** None of (b)–(c3′) applies. We claim that $`p`$ or $`q`$ has two neighbours that are consecutive on $`Z_2`$.

  *Proof of the claim.* Let $`U = N(p)`$ and $`V = N(q)`$, and let $`A = \lbrace i : s_ {i+1} \in U \rbrace`$, $`B = \lbrace i : s_i \in V \rbrace`$, subsets of $`\lbrace 1, \dots, n-1 \rbrace`$ with $`\lvert A \rvert + \lvert B \rvert \ge n`$. Since (c1), (c2) and (c3) do not apply, every common element of $`A`$ and $`B`$ lies in $`I = [a, b-1]`$, a set of $`r - 1`$ indices. Outside $`I`$ the sets $`A`$ and $`B`$ are disjoint, so together they have at most $`n - r`$ elements there, and

  ```math
  \lvert U \cap \lbrace z_2, \dots, z_r \rbrace \rvert + \lvert V \cap \lbrace z_1, \dots, z_ {r-1} \rbrace \rvert = \lvert A \cap I \rvert + \lvert B \cap I \rvert \ge r . \qquad (1)
  ```

  The same count for $`P^{\ast}`$, using that (c1), (c2′) and (c3′) do not apply, gives

  ```math
  \lvert U \cap \lbrace z_1, \dots, z_ {r-1} \rbrace \rvert + \lvert V \cap \lbrace z_2, \dots, z_r \rbrace \rvert \ge r . \qquad (2)
  ```

  Suppose neither $`U`$ nor $`V`$ contains two consecutive vertices of $`Z_2`$. A set of $`r - 1`$ consecutive vertices of $`Z_2`$ then contains at most $`\lfloor r/2 \rfloor`$ elements of $`U`$ (or of $`V`$). By (1), $`r`$ is even and both terms equal $`r/2`$; this forces $`U \cap \lbrace z_2, \dots, z_r \rbrace = \lbrace z_2, z_4, \dots, z_r \rbrace`$ and $`V \cap \lbrace z_1, \dots, z_ {r-1} \rbrace = \lbrace z_1, z_3, \dots, z_ {r-1} \rbrace`$. Then $`z_1 \notin U`$ (as $`z_2 \in U`$) and $`z_r \notin V`$ (as $`z_ {r-1} \in V`$), so the left side of (2) equals $`(r/2 - 1) + (r/2 - 1) = r - 2`$, a contradiction. $`\square`$

  *Tucking.* Suppose $`z_t, z_ {t+1} \in N(p)`$; the case of $`q`$ is the mirror image. Let $`P^{g}`$ and $`P^{\ast g}`$ be obtained from $`P`$ and $`P^{\ast}`$ by removing $`p`$ from the front and inserting it between $`z_t`$ and $`z_ {t+1}`$. Both are Hamiltonian paths.

  - $`P \approx P^{g}`$. On $`P`$, $`\mathrm{bb}(p, z_ {t+1})`$ is legal ($`z_ {t+1}`$ is in position $`a + t \ge 3`$) and gives $`M = z_t \cdots z_1\, L \cdots s_2\, p\, z_ {t+1} \cdots q`$. If $`Z_1 = \lbrace p \rbrace`$ then $`M = P^{g}`$. Otherwise $`s_2`$ is the first vertex of $`P^{g} = s_2 \cdots L\, z_1 \cdots z_t\, p\, z_ {t+1} \cdots q`$, and $`\mathrm{bb}(s_2, p)`$ on $`P^{g}`$ is legal and also gives $`M`$.
  - $`P^{\ast} \approx P^{\ast g}`$ in the same way, using $`\mathrm{bb}(p, z_t)`$ on $`P^{\ast}`$.
  - $`P^{g} = Z_1' \hat{Z} Z_3`$ and $`P^{\ast g} = Z_1' \hat{Z}^{R} Z_3`$ with $`Z_1' = Z_1 - p`$ and $`\hat{Z} = z_1 \cdots z_t\, p\, z_ {t+1} \cdots z_r`$. Since $`\lvert Z_1' \rvert + \lvert Z_3 \rvert`$ is smaller by one, the induction hypothesis gives $`P^{g} \approx P^{\ast g}`$.

  Hence $`P \approx P^{\ast}`$. $`\square`$

The induction never changes the graph, so the Ore condition is available at every level.

### Lemma 3 (relocating one vertex)

Let $`w \in V(G)`$, $`H = G - w`$, and let $`\Pi = p_1 \cdots p_m`$ ($`m = n - 1`$) be a Hamiltonian path of $`H`$. The *positions* of $`w`$ in $`\Pi`$ are: the left end if $`p_1 \sim w`$; the right end if $`p_m \sim w`$; and each gap $`i`$ ($`1 \le i \le m-1`$) with $`p_i, p_ {i+1} \in N(w)`$. Inserting $`w`$ at a position gives a Hamiltonian path of $`G`$, a *lift* of $`\Pi`$. (Not every Hamiltonian path of $`G`$ is a lift: an interior $`w`$ whose path neighbours are non-adjacent is not.)

- **(L0)** The number of positions is at least $`2d(w) + 2 - n`$; in particular it is at least $`2`$ if $`d(w) \ge n/2`$.
- **(L1)** If $`G`$ is Ore, all lifts of $`\Pi`$ are $`\approx`$.
- **(L2)** If $`\Pi`$ has at least two positions and $`\Pi'`$ is obtained from $`\Pi`$ by a backbite of $`H`$, then some lift of $`\Pi`$ equals, or is one backbite of $`G`$ away from, some lift of $`\Pi'`$.
- **(L3)** If $`G`$ is Ore, every Hamiltonian path of $`G`$ is $`\approx`$ to one that has $`w`$ as an endpoint.

*Proof of (L0).* Pad the $`0/1`$ sequence $`\big( [p_i \sim w] \big)_ {i=1}^{m}`$ with a $`1`$ at each end. Positions are the pairs of adjacent $`1`$'s among the $`m + 1 = n`$ adjacent pairs. Each of the $`m - d(w) = n - 1 - d(w)`$ zeros spoils at most two pairs, so at least $`n - 2(n - 1 - d(w)) = 2d(w) + 2 - n`$ pairs remain. $`\square`$

*Proof of (L1).* We connect any two lifts.

- Left end and gap $`i`$: On $`w p_1 \cdots p_m`$, $`\mathrm{bb}(w, p_ {i+1})`$ gives $`p_i \cdots p_1\, w\, p_ {i+1} \cdots p_m`$. For $`i = 1`$ this is the gap lift itself; for $`i \ge 2`$, $`\mathrm{bb}(p_1, w)`$ on the gap lift $`p_1 \cdots p_i\, w\, p_ {i+1} \cdots p_m`$ gives the same path. The right end and a gap are handled symmetrically.
- Left end and right end: On $`w p_1 \cdots p_m`$, $`\mathrm{bb}(p_m, w)`$ gives $`p_1 \cdots p_m w`$.
- Two gaps $`i < j`$, with an endpoint of $`\Pi`$ in $`N(w)`$: Pass through the lift at that end.
- Two gaps $`i < j`$, with $`p_1, p_m \notin N(w)`$: As $`p_1 \not\sim w`$, $`d(p_1) + d(w) \ge n`$. The sets $`\lbrace l : p_1 \sim p_ {l+1} \rbrace`$ and $`\lbrace l : p_l \sim w \rbrace`$ lie in $`\lbrace 1, \dots, m - 1 \rbrace`$ (because $`p_m \not\sim w`$), which has $`n - 2`$ elements, and their sizes add up to at least $`n`$; so they meet in some $`l`$, and $`l \ge 2`$ since $`p_1 \not\sim w`$. Put $`k = l + 1 \ge 3`$ and $`\Pi' = \mathrm{bb}(p_1, p_k)\Pi = p_ {k-1} \cdots p_1 p_k \cdots p_m`$, whose left end $`p_ {k-1}`$ is in $`N(w)`$. If $`k - 1 \notin \lbrace i, j \rbrace`$, the same backbite $`\mathrm{bb}(p_1, p_k)`$ maps the gap $`i`$ and gap $`j`$ lifts of $`\Pi`$ to lifts of $`\Pi'`$. If $`k - 1 = i`$, then $`\mathrm{bb}(p_1, p_ {i+1})`$ maps the gap $`i`$ lift $`p_1 \cdots p_i\, w\, p_ {i+1} \cdots`$ to $`w\, p_i \cdots p_1\, p_ {i+1} \cdots`$, the left-end lift of $`\Pi'`$, and maps the gap $`j`$ lift to a lift of $`\Pi'`$; the case $`k - 1 = j`$ is symmetric. All lifts of $`\Pi'`$ are $`\approx`$ by the previous cases. $`\square`$

*Proof of (L2).* By symmetry let $`\Pi' = \mathrm{bb}(p_1, p_k)\Pi`$. If $`\Pi`$ has a gap position $`i \ne k - 1`$, or the right end, apply the same backbite to that lift; it is legal in $`G`$ and gives a lift of $`\Pi'`$. Otherwise the positions are exactly the gap $`k - 1`$ and the left end, and $`\mathrm{bb}(p_1, p_k)`$ on $`p_1 \cdots p_ {k-1}\, w\, p_k \cdots p_m`$ gives $`w\, p_ {k-1} \cdots p_1\, p_k \cdots p_m`$, the left-end lift of $`\Pi'`$. $`\square`$

*Proof of (L3).* Let the path be $`e \cdots x\, w\, y \cdots f`$. If $`e \sim f`$, rotate the cycle until the missing edge is $`xw`$. Otherwise take a crossing index (Fact 1). If it is at the edge $`xw`$ (so $`e \sim w`$ and $`f \sim x`$), then $`\mathrm{bb}(f, x)`$ deletes $`xw`$ and makes $`w`$ an endpoint. If it is at the edge $`wy`$ (so $`e \sim y`$), then $`\mathrm{bb}(e, y)`$ deletes $`wy`$. Any other crossing index closes the path into a Hamiltonian cycle through $`x\, w\, y`$; rotate. $`\square`$

**Consequence.** If $`G`$ is Ore and $`d(w) \ge n/2`$, the component $`\lambda_w(\Pi)`$ of $`R(G)`$ that contains the lifts of $`\Pi`$ is well defined (by (L0), (L1)) and is constant on components of $`R(G - w)`$ (by (L2)). Here $`G - w`$ need not be Ore.

*Earlier sources.* Lifts, the run count behind (L0), and steps like (L1)–(L3) appear in Garib's Lemma 2 (27 Nov 2026) and Çam's Lemma 3 (from 26 Nov 2026), under stronger hypotheses. Let $`H`$ be the graph before the vertex is added and $`m`$ its order. Garib assumes that $`H`$ has minimum degree at least $`(m+2)/2`$ and that the new vertex has at least $`(m+3)/2`$ neighbours. Çam assumes that $`H`$ has minimum degree at least $`m/2 + 2`$ and that the new vertex has at least $`m/2 + 2`$ neighbours. Their lemmas are statements of the form of Lift in Theorem 4 below. Here only $`G`$ is assumed to be Ore (with $`d(w) \ge n/2`$ where needed), and $`G - w`$ need not be Ore. We found no earlier source for (L1)–(L3) under these hypotheses.

### Theorem 4 (reduction by a vertex)

Let $`G`$ be Ore, $`d(w) \ge n/2`$, $`x \in N(w)`$, and $`Y \subseteq N(w) \setminus N[x]`$. If $`\lvert Y \rvert \ge 2`$, assume also $`d(x) \ge n/2`$. Let

```math
H^{+} = (G - w) + \lbrace xy : y \in Y \rbrace .
```

If $`R(H^{+})`$ is connected, then $`R(G)`$ is connected.

Three special cases:

- **Lift** ($`Y = \emptyset`$): if $`R(G - w)`$ is connected, so is $`R(G)`$.
- **Lift+** ($`Y = \lbrace y \rbrace`$): if $`R(G - w + xy)`$ is connected for some non-adjacent $`x, y \in N(w)`$, then $`R(G)`$ is connected.
- **Contraction** ($`Y = N(w) \setminus N[x]`$): $`H^{+}`$ is isomorphic to the graph $`G / xw`$ obtained by contracting the edge $`xw`$.

*Earlier sources.* Lift is the analogue of Garib's Lemma 2 and Çam's Lemma 3, under the weaker hypotheses described after Lemma 3. We found no earlier source for Theorem 4 with virtual edges, that is, for Lift+, Contraction and the general case. Since $`G`$ is Ore, Estereg's theorem gives the conclusion of Theorem 4 outright. What this note adds is a proof of the implication that uses no computer.

*Proof.* Call the edges $`xy`$, $`y \in Y`$, *virtual*. A Hamiltonian path $`\Pi`$ of $`H^{+}`$ uses $`0`$, $`1`$ or $`2`$ virtual edges, since they all meet $`x`$. Define a component $`\kappa(\Pi)`$ of $`R(G)`$:

- *Type 0* (no virtual edge): $`\Pi`$ is a Hamiltonian path of $`G - w`$, and $`\kappa(\Pi) = \lambda_w(\Pi)`$.
- *Type 1* (one virtual edge $`xy`$): $`\Pi^{w}`$, obtained by inserting $`w`$ between $`x`$ and $`y`$, is a Hamiltonian path of $`G`$ (as $`w \sim x`$, $`w \sim y`$). Let $`\kappa(\Pi)`$ be its component.
- *Type 2* (two virtual edges, $`\cdots y\, x\, y' \cdots`$): this needs $`\lvert Y \rvert \ge 2`$, so $`d(x) \ge n/2`$. Renaming $`x`$ to $`w`$ gives a Hamiltonian path $`\Pi[x \to w]`$ of $`G - x`$ (as $`w \sim y, y'`$ and no other path edge meets $`x`$). Let $`\kappa(\Pi) = \lambda_x(\Pi[x \to w])`$.

We show that $`\kappa(\Pi) = \kappa(\Pi')`$ whenever $`\Pi'`$ is obtained from $`\Pi`$ by a backbite of $`H^{+}`$. A backbite adds one edge and deletes one, so the type changes by at most one, and it suffices to treat the following transitions (the others are their reverses).

- **0 → 0.** The move adds a real edge, so it is a backbite of $`G - w`$; use (L2) and (L1).
- **0 → 1.** The move adds a virtual edge $`xy`$, so the pivot is $`x`$ or $`y`$. If $`\Pi = x\, s_2 \cdots s_ {k-1}\, y \cdots`$, then $`\Pi' = s_ {k-1} \cdots s_2\, x\, y \cdots`$; the lift $`w\, x\, s_2 \cdots s_ {k-1}\, y \cdots`$ of $`\Pi`$ goes by $`\mathrm{bb}(w, y)`$ to $`s_ {k-1} \cdots s_2\, x\, w\, y \cdots = \Pi'^{w}`$. If $`\Pi = y\, s_2 \cdots s_ {k-1}\, x \cdots`$, the lift $`w\, y\, s_2 \cdots`$ goes by $`\mathrm{bb}(w, x)`$ to $`\Pi'^{w}`$.
- **1 → 1, same virtual edge.** The move neither adds nor deletes $`xy`$, so its target and the target's predecessor are not $`\lbrace x, y \rbrace`$ in some order. Hence the same backbite applied to $`\Pi^{w}`$ is legal (positions only grow) and gives $`\Pi'^{w}`$.
- **1 → 1, switching.** The virtual edge $`xy`$ is replaced by $`xy'`$. The move adds $`xy'`$ and deletes $`xy`$. A backbite at $`x`$ cannot delete an edge at $`x`$, so the pivot is $`y'`$: $`\Pi = y' \cdots y\, x \cdots`$ and $`\Pi' = y \cdots y'\, x \cdots`$. Then $`\mathrm{bb}(y', w)`$ on $`\Pi^{w} = y' \cdots y\, w\, x \cdots`$ gives $`y \cdots y'\, w\, x \cdots = \Pi'^{w}`$.
- **1 → 2, first kind.** The pivot is $`x`$. Then $`\Pi = x\, y\, a_1 \cdots a_m\, y'\, b \cdots`$ and $`\Pi' = a_m \cdots a_1\, y\, x\, y'\, b \cdots`$. Now $`\Pi^{w} = x\, w\, y\, a_1 \cdots y'\, b \cdots`$ is the left-end lift (with respect to $`x`$) of $`\Xi = w\, y\, a_1 \cdots a_m\, y'\, b \cdots`$, a Hamiltonian path of $`G - x`$, and $`\Pi'[x \to w] = \mathrm{bb}(w, y')\,\Xi`$. So $`\kappa(\Pi) = \lambda_x(\Xi) = \lambda_x(\Pi'[x \to w]) = \kappa(\Pi')`$ by (L2) and (L1) for $`x`$.
- **1 → 2, second kind.** The pivot is $`y'`$. The move deletes the real edge $`sx`$ at $`x`$: $`\Pi = y'\, A\, s\, x\, y\, B`$ and $`\Pi' = s\, A^{R}\, y'\, x\, y\, B`$, so $`\Pi'[x \to w] = s\, A^{R}\, y'\, w\, y\, B`$. Its left-end lift $`x\, s\, A^{R}\, y'\, w\, y\, B`$ (with respect to $`x`$; $`x \sim s`$) goes by $`\mathrm{bb}(x, w)`$ to $`y'\, A\, s\, x\, w\, y\, B = \Pi^{w}`$.
- **2 → 2.** Either the move touches no edge at $`x`$, and the same backbite acts on $`\Pi[x \to w]`$ in $`G - x`$; or it switches a virtual edge, $`\Pi = y'' \cdots y'\, x\, y \cdots`$ to $`\Pi' = y' \cdots y''\, x\, y \cdots`$, and $`\mathrm{bb}(y'', w)`$ acts in the same way on $`\Pi[x \to w]`$. Use (L2) for $`x`$.
- **0 → 2** is impossible, since one move adds only one edge.

So $`\kappa`$ is constant on components of $`R(H^{+})`$. By (L3), every Hamiltonian path of $`G`$ is $`\approx`$ to a path with $`w`$ as an endpoint, that is, to an end-lift of a type 0 path $`\Pi`$, which lies in $`\kappa(\Pi)`$. If $`R(H^{+})`$ is connected, $`\kappa`$ takes one value and $`R(G)`$ is connected. $`\square`$

**When is the smaller graph again Ore?** (Elementary degree counting.)

- $`G - w`$ is Ore if and only if $`N(w)`$ contains no tight pair.
- $`H^{+}`$ is Ore if and only if every tight pair inside $`N(w)`$ meets $`Y \cup \lbrace x \rbrace`$. In particular $`G - w + xy`$ is Ore if and only if every tight pair inside $`N(w)`$ meets $`\lbrace x, y \rbrace`$, and $`G / xw`$ is Ore if and only if $`N(x) \cap N(w)`$ contains no tight pair.
- $`G - w + K[N(w)]`$ (make $`N(w)`$ a clique) is always Ore.

### Theorem 5 (Domination Lemma)

Let $`G`$ be Ore, and let $`u \not\sim v`$ with $`N(v) \subseteq N(u)`$ and $`d(v) \ge n/2`$. If $`R(G + uv)`$ is connected, then $`R(G)`$ is connected.

*Earlier sources.* Theorem 5 is a special case of Estereg's Proposition 4 (Proposition 3.4 of their paper), which needs no domination hypothesis and preserves components, but which rests on computer-checked certificates (see Section 4). We found no earlier computer-free proof of Theorem 5.

*Proof.* Let $`H = G - v`$. Let $`P'`$ be a Hamiltonian path of $`G + uv`$ that uses $`uv`$. If $`v`$ is interior, its other path neighbour $`b`$ lies in $`N(v) \subseteq N(u)`$, so deleting $`v`$ leaves a Hamiltonian path $`\Pi(P')`$ of $`H`$ (the edge $`ub`$ is real); if $`v`$ is an endpoint, deleting it also leaves a Hamiltonian path of $`H`$. Define $`\mu(P') = \lambda_v(\Pi(P'))`$, using the Consequence of Lemma 3 for $`v`$ in $`G`$; for a Hamiltonian path $`P`$ of $`G`$ let $`\mu(P)`$ be its component in $`R(G)`$. We show that $`\mu`$ is invariant under backbites of $`G + uv`$.

- Neither path uses $`uv`$: The move is a backbite of $`G`$.
- Both paths use $`uv`$: We show that $`\Pi(P'') = \Pi(P')`$ or that $`\Pi(P'')`$ is one backbite of $`H`$ away from $`\Pi(P')`$; then (L2) and (L1) give $`\mu(P') = \mu(P'')`$. Let the move be $`\mathrm{bb}(e, t)`$, deleting the edge $`st`$; neither $`et`$ nor $`st`$ is $`uv`$. If $`v \notin \lbrace e, s, t \rbrace`$, the same backbite acts on $`\Pi(P')`$ and gives $`\Pi(P'')`$; it is legal there unless $`t`$ drops to position $`2`$, which happens only for $`P' = u\, v\, t \cdots`$, and then $`P'' = v\, u\, t \cdots`$ and $`\Pi(P'') = \Pi(P')`$. If $`v = e`$, then $`P' = v\, u \cdots s\, t \cdots`$ and $`P'' = s \cdots u\, v\, t \cdots`$, so $`\Pi(P'') = \mathrm{bb}(u, t)\,\Pi(P')`$ (legal as $`t \in N(v) \subseteq N(u)`$), or $`\Pi(P'') = \Pi(P')`$ if $`s = u`$. If $`v = t`$, then $`P' = e \cdots s\, v\, u \cdots`$ and $`P'' = s \cdots e\, v\, u \cdots`$, so $`\Pi(P'') = \mathrm{bb}(e, u)\,\Pi(P')`$, legal as $`e \in N(v) \subseteq N(u)`$. If $`v = s`$, then $`P' = e \cdots u\, v\, t \cdots`$ and $`P'' = v\, u \cdots e\, t \cdots`$, so $`\Pi(P'') = \mathrm{bb}(e, t)\,\Pi(P')`$, or $`\Pi(P'') = \Pi(P')`$ if $`e = u`$.
- The move deletes $`uv`$, with target $`v`$: $`P' = e \cdots u\, v\, b \cdots f \to P'' = u \cdots e\, v\, b \cdots f`$. With $`\Pi = \Pi(P') = e \cdots u\, b \cdots f`$, the lift $`v\, e \cdots u\, b \cdots f`$ of $`\Pi`$ goes by $`\mathrm{bb}(v, b)`$ to $`P''`$. If $`v`$ is an endpoint ($`b \cdots f`$ empty), $`P''`$ is itself that lift.
- The move deletes $`uv`$, with target $`u`$: $`P' = e \cdots b\, v\, u \cdots f \to P'' = v\, b \cdots e\, u \cdots f`$. If $`e \ne b`$, $`P''`$ is the left-end lift of $`\mathrm{bb}(e, u)\Pi(P') = b \cdots e\, u \cdots f`$; if $`e = b`$, $`P''`$ is the left-end lift of $`\Pi(P')`$ itself. Use (L2).
- Moves that add $`uv`$ are the reverses of these.

So $`\mu`$ is constant on components of $`R(G + uv)`$, and if $`R(G + uv)`$ is connected, all Hamiltonian paths of $`G`$ have the same $`\mu`$, which is their component in $`R(G)`$. $`\square`$

### Corollary 6 (parity)

If $`n`$ is odd and $`\delta(G) \ge n/2`$, then $`\delta(G) \ge (n+1)/2`$ and every $`G - w`$ has minimum degree at least $`(n-1)/2`$, so it satisfies the conjecture's hypothesis on $`n - 1`$ vertices. By Lift, Conjecture 7.8 for $`n - 1`$ implies it for $`n`$. Likewise, the conjecture for even $`n`$ follows from the statement "for odd $`N`$, $`\delta(H) \ge (N-1)/2`$ implies $`R(H)`$ connected" applied to $`N = n - 1`$, which is a stronger statement than the conjecture at odd orders.

*Earlier sources.* The parity observation is not new. Estereg's PROOF.md, §9.5, notes that induction on $`n`$ by deleting a vertex works in only one parity direction. Çam's §8 proves, with computer assistance (30 Nov 2026, not formalised), exactly the odd-order statement of the second sentence (his Theorem KD), and his §7 has an anchored analogue of the first sentence (his Theorem 3). Both conclusions of Corollary 6 now also follow from Estereg's theorem.

### Corollary 7 (complements of chordal graphs)

If $`\delta(G) \ge n/2`$ and the complement $`\overline{G}`$ is chordal, then $`R(G)`$ is connected. This includes every complete multipartite graph whose parts have size at most $`n/2`$, in particular $`K_ {k,k}`$ for $`k \ge 2`$, which contains no triangle and so is not covered by Kazazi's Theorem 1.1.

*Proof.* Induction on the number of edges of $`\overline{G}`$; if there are none, $`G = K_n`$, which contains a spanning squared path, so $`R(G)`$ is connected by Theorem 1.1. Otherwise some component of $`\overline{G}`$ has an edge. A chordal graph has a simplicial vertex in every component, so there is a vertex $`u`$ with $`\overline{G}`$-neighbours that form a clique of $`\overline{G}`$; let $`v`$ be one of them. Then $`N_G(v) \subseteq N_G(u)`$: if $`z \sim_G v`$ and $`z \ne u`$ but $`z \not\sim_G u`$, then $`z`$ and $`v`$ are both $`\overline{G}`$-neighbours of $`u`$, hence $`\overline{G}`$-adjacent, contradicting $`z \sim_G v`$. The graph $`G`$ is Ore and $`d(v) \ge n/2`$, so by Theorem 5 it suffices that $`R(G + uv)`$ is connected. Now $`G + uv`$ again has minimum degree at least $`n/2`$, and its complement $`\overline{G} - uv`$ is chordal: a cycle of length at least $`4`$ in $`\overline{G} - uv`$ either avoids $`u`$, and then a chord of it in $`\overline{G}`$ is not $`uv`$, or passes through $`u`$, and then the two cycle neighbours of $`u`$ are adjacent (as $`u`$ is still simplicial), which is a chord. Apply induction. $`\square`$

Kazazi's Theorem 1.1 applies to some of these graphs (for instance $`K_ {3,3,3}`$ contains a spanning squared path) but not to $`K_ {k,k}`$.

*Earlier sources.* The case $`K_ {k,k}`$ is in Garib's write-up (27 Nov 2026), with a computer-free proof. It covers, more generally, every graph with minimum degree at least $`n/2`$ that contains a spanning $`K_ {\lfloor n/2 \rfloor, \lceil n/2 \rceil}`$. We found no earlier source for Corollary 7 beyond that bipartite case. Its conclusion now also follows from Estereg's theorem.

### Corollary 8 (small orders, through the lemmas only)

Call an Ore graph *certified* if it contains a spanning squared Hamiltonian path (so Theorem 1.1 applies), or if Theorem 5 leads from it to a certified graph $`G + uv`$, or Theorem 4 leads from it to an $`H^{+}`$ that is a certified Ore graph or contains a spanning squared path. Every certified graph has connected $`R(G)`$. A computer search (Section 5) certifies **every Ore graph with at most 9 vertices** (4,942 graphs on 9 vertices), without enumerating any Hamiltonian path. With Lift and Domination alone, some graphs are left over: the prism $`K_3 \square K_2`$ on 6 vertices (graph6 `EUxo`), one graph on 7 vertices, 9 graphs on 8 vertices and 19 on 9 vertices; adding Lift+ removes all of them. (Most Ore graphs this small contain a spanning squared path: 4,788 of the 4,942 on 9 vertices.)

The same certification, extended to graphs with minimum degree at least $`5`$ on $`10`$ vertices and then Lift to $`n = 11`$, was reported in the original working notes but has **not** been re-run for this note; exhaustive enumeration of Hamiltonian paths up to $`n = 12`$ has been reported by others (see [Prior work](#prior-work)).

*Earlier sources.* The conclusion of Corollary 8 is superseded. Çam reports exhaustive checks of connectivity for every Ore graph with at most 9 vertices, and of Conjecture 7.8 up to 12 vertices, and Estereg's theorem covers all orders. Corollary 8 records only that the lemmas of this note, together with Kazazi's Theorem 1.1, suffice for every Ore graph with at most 9 vertices, without enumerating paths.

## 4. Relation to the Estereg proof

**Proposition 4 is the closure lemma.** Estereg proves the Ore form by induction on the number of non-edges, starting from $`K_n`$. The inductive step is their Proposition 4 (Proposition 3.4, "edge deletion", in their paper). Let $`F`$ be Ore and $`u \not\sim v`$. Then, by Proposition 4, two Hamiltonian paths of $`F`$ that lie in the same component of $`R(F + uv)`$ already lie in the same component of $`R(F)`$.

An earlier draft of this note listed a weaker implication as the missing closure lemma: for Ore $`G`$ and a non-edge $`uv`$, connectivity of $`R(G + uv)`$ implies connectivity of $`R(G)`$. Proposition 4 is that closure lemma, in a stronger form that preserves components. Estereg reduces it to a Key Lemma about paths through the new edge. The Key Lemma is proved by 3,304 machine-found derivations (one set for the Dirac split rule and one for the Ore split rule), which are checked by two independently written Python programs and in Lean. Theorem 5 of this note is the special case of Proposition 4 in which $`N(v) \subseteq N(u)`$ and $`d(v) \ge n/2`$, with a computer-free proof.

Proposition 4 is false without the global Ore condition. Take the 7-vertex graph `F?zew` (graph6, vertices numbered from 0 as in networkx) and $`uv = \lbrace 2, 6 \rbrace`$. Then $`d(u) + d(v) = n`$, yet $`R(G)`$ has two components while $`R(G + uv)`$ is connected. Estereg's PROOF.md names `F?zew` as such an example. Çam (§6, item 5) reports that the closure statement with threshold $`n`$ already fails on 7 vertices.

**A computer-free proof of Proposition 4 is open.** We know of no computer-free proof of Proposition 4. Estereg's Corollary B (§10.3 of their paper) says what such a proof amounts to. Define the *edge distance* of two Hamiltonian paths $`X`$ and $`X'`$ as the number of edges of $`X`$ that are not edges of $`X'`$. It counts edge replacements; it is neither the size of the symmetric difference nor a number of backbites. A graph satisfies (L3) if any two of its Hamiltonian paths at edge distance at most 3 lie in the same component of its reconfiguration graph. Corollary B reads:

> Let the class be either the graphs with minimum degree at least $`n/2`$, or the graphs that satisfy Ore's condition. Then $`R(G)`$ is connected for every graph $`G`$ of the class if and only if every graph of the class satisfies (L3).

The equivalence is quantified over the whole class, which is closed under adding edges. It is not a statement about a single graph. Its proof passes through Proposition 4:

- Proposition 4 for all Ore graphs gives the Ore form, by the induction on non-edges. The Ore form gives (L3) trivially.
- Conversely, (L3) in an Ore graph gives the Key Lemma, and hence Proposition 4, for that graph. This step goes through their Theorem A, a table of 88 chains that, in their words, a person can check line by line.

So a computer-free proof of Proposition 4 for all Ore graphs amounts to a computer-free proof of (L3) for all Ore graphs. The same holds for the Dirac class.

**Where Theorem 2 fits.** Estereg's §10.5 ("What remains for a computer-free proof") splits (L3) into two parts. The first part is finite tables of rearrangements that need no degree condition and that a person can check. The second part is 11 block patterns that need their crossing lemma. Write $`X`$ as the sequence of the maximal blocks that it shares with $`X'`$. Up to symmetry, the patterns at edge distance 2 are:

- the 2-opt, $`(A, B, C) \to (A, B^{R}, C)`$;
- the block swap, $`(A, B, C) \to (A, C, B)`$;
- the double reversal, $`(A, B, C) \to (A, B^{R}, C^{R})`$.

Eight more patterns occur at edge distance 3. The 2-opt pattern is their Lemma 9.2, and their research-k3 report calls it the hardest of the eleven. Theorem 2 proves this pattern by hand, for Ore graphs and for all block lengths. The other ten patterns and the tables are not addressed here. So this note gives no computer-free proof of (L3), of Proposition 4 or of the conjecture.

**A second route.** Let $`G`$ be Ore and $`d(w) \ge n/2`$. A computer-free proof of the following implication would also give a computer-free proof of the Ore form: if $`R(G - w + K[N(w)])`$ is connected, then $`R(G)`$ is connected. The graph $`G - w + K[N(w)]`$, in which $`N(w)`$ is made a clique, is always Ore, so induction on $`n`$ applies. Theorem 4 is the special case in which the virtual edges form a star at one vertex $`x`$. The obstacle is Hamiltonian paths that use two disjoint virtual edges. Estereg's theorem gives the conclusion of the implication; what is open is a proof without a computer.

**Irreducible graphs.** The reductions of Section 3 lead to an Ore graph only if some step applies: a pair as in Theorem 5, or a vertex $`w`$ with $`d(w) \ge n/2`$ for which $`N(w)`$ has no tight pair (Lift), or all tight pairs in $`N(w)`$ meet $`\lbrace x, y \rbrace`$ for a non-adjacent pair $`x, y \in N(w)`$ (Lift+), or $`N(x) \cap N(w)`$ has no tight pair for an edge $`xw`$ with $`d(x), d(w) \ge n/2`$ (Contraction). For $`9`$-regular graphs on $`18`$ vertices it can happen that none applies. Two examples (graph6):

```
QU^rPkroelHJqTA|avLpdzLQdMo
Q|drteZBrWadqNpTcxidhA^VkAw
```

For both, `verify.py` confirms that they are $`9`$-regular and that no reduction to an Ore graph exists. Their reconfiguration graphs are too large for direct enumeration. The working notes report that such graphs become common among random $`n/2`$-regular graphs as $`n`$ grows; we have not re-checked those frequencies. So Theorems 4 and 5 alone do not give a computer-free proof of the conjecture.

**Two cautionary facts** (computed by `verify.py`):

- Hamiltonicity does not imply connectivity: `IpSAHG@Ag` ($`n = 10`$, $`\delta = 2`$, Hamiltonian) has $`R(G)`$ with components of sizes $`4`$ and $`18`$. This graph is isomorphic to the 10-vertex example in Çam's §6, item 3 (we checked the isomorphism with networkx).
- Two Hamiltonian cycles can lie in different components: `KhEGGCPGG?oP` ($`n = 12`$) has exactly two Hamiltonian cycles, in different components. The trureturing report gives a 16-vertex example of the same kind, with minimum degree 2.

## 5. Reproduce

Requirements: Python 3.9 or later, `networkx`, and nauty (`nauty-geng` and `nauty-labelg`, or `geng` and `labelg`). Then

```
python3 verify.py > results.txt          # about 11 minutes on one core
python3 verify.py --quick                # n <= 7 only, a few minutes
```

The program is self-contained and independent of the code that produced the original working notes. Its output for this note is in [`results.txt`](results.txt). It does the following.

1. Builds $`R(G)`$ explicitly for every Ore graph with $`n \le 8`$ (503 graphs on 8 vertices, 943,908 Hamiltonian paths in total) and finds it connected in every case.
2. Tests Theorem 2, (L1) and (L3) as statements on the same graphs. Because of item 1 these tests cannot fail; they check the code.
3. Runs the proofs of Fact 1, Theorem 2, (L1) and (L3) as algorithms and checks that every step is a legal backbite: all Hamiltonian paths of all Ore graphs with $`n \le 7`$, a sample for $`n = 8`$, and random paths in $`K_ {4,4}`$, $`K_ {5,5}`$, $`K_ {6,6}`$, $`K_ {3,3,3}`$ and two Dirac circulants on 10 and 12 vertices. Every branch of the proofs (including tucking) is exercised.
4. Checks, for every Ore graph with $`n \le 7`$ and every admissible $`(w, x, Y)`$, respectively $`(u, v)`$, every backbite of $`H^{+}`$, respectively $`G + uv`$, against the local witness given in the proofs of Theorems 4 and 5 (equality, or one backbite, between the stated representatives, plus the position counts needed for (L2)). No global component information is used, so this is a real test of the case analysis.
5. Tests Theorems 4 and 5 as implications for $`n \le 8`$. Since every Ore graph with $`n \le 8`$ has connected $`R(G)`$, these tests are vacuous; this is reported in the output.
6. Corollary 7: explicit $`R(G)`$ for $`K_ {3,3}`$, $`K_ {4,4}`$, $`K_ {2,2,2}`$, $`K_ {3,3,3}`$, and the chain of Domination steps (all hypotheses checked at every step) for every graph with $`n \le 10`$, $`\delta \ge n/2`$ and chordal complement.
7. The examples of Section 4.
8. The certification of Corollary 8 for $`n \le 9`$, with three rule sets.

The docstring of `verify.py` still gives the earlier working title of this note. The program and its output are unchanged, and nothing they print depends on the reframing. The tests of Estereg's claims mentioned in the status box were made with separate code, which is not part of this folder.

## Prior work

- A. Kazazi, *Connectivity of the reconfiguration graph of Hamiltonian paths*, [arXiv:2610.05068](https://arxiv.org/abs/2610.05068) (2026). Source of the question, of Theorem 1.1, Theorem 7.1 and Conjecture 7.8.
- P. Kleer, V. Patel, F. Stroh, *Switch-based Markov chains for sampling Hamiltonian cycles in dense graphs*, Electron. J. Combin. 27(4) (2020) P4.29, [arXiv:2011.09726](https://arxiv.org/abs/2011.09726). Any two Hamiltonian cycles of a graph with $`\delta \ge n/2 + 7`$ are joined by switches of size at most $`10`$. Their argument passes through 2-factors and does not give backbite sequences.
- Fact 1 is the counting step in the proof of Ore's theorem (O. Ore, 1960). A path-insertion count of the same type is Lemma 3.2 of E. Flandrin, H. Li, J. Shu (LRI report 1341, 2002; Discrete Math. 307 (2007) 1291–1297), as pointed out in the Estereg repository below.
- L. Pósa (1976) introduced rotations; in the polymer literature backbites go back to M. L. Mansfield (1982), and Oberdorf, Ferguson, Jacobsen and Kondev ([cond-mat/0508094](https://arxiv.org/abs/cond-mat/0508094)) note that ergodicity of the move was unknown.

**Work posted after Kazazi's paper.** All of the following are GitHub write-ups produced with AI assistance and, by their own account, not reviewed by a human referee. In date order:

- the-omega-institute/trureturing, [issue #20137](https://github.com/the-omega-institute/trureturing/issues/20137) (22 Oct 2026). It records the conjecture as unresolved and reduces it to connecting paths of different Hamiltonian cycles, which is the content of Fact 1 above. It gives a 16-vertex graph of minimum degree 2 in which two Hamiltonian cycles lie in different components.
- E. Çam, [the-arma-of-owl/kazazi-backbite-asymptotic](https://github.com/the-arma-of-owl/kazazi-backbite-asymptotic) (public from 26 Nov 2026; version 1.11 of 30 Nov 2026). Its contents, as far as they touch this note:
  - an asymptotic version of the conjecture, with a Lean formalization: minimum degree at least $`(1/2 + \gamma)n`$ suffices for large $`n`$;
  - exhaustive checks of the conjecture for $`n \le 12`$, and of connectivity for every Ore graph with $`n \le 9`$;
  - Fact A, which is our Fact 1 with its consequence, and Fact B, which is our step (a);
  - a vertex-extension lemma (Lemma 3), under stronger hypotheses than our Lemma 3 and Lift;
  - the Hamiltonian 10-vertex example with disconnected $`R(G)`$ (our `IpSAHG@Ag`, up to isomorphism), and failures of the closure statement on 7 vertices;
  - an anchored conjecture (one endpoint fixed), and an anchored "Reversal Lemma", which is a different statement from our Theorem 2 and is open there for even $`n`$;
  - Theorems KD and KD-Ore, added on 30 Nov 2026. Theorem KD covers odd $`n`$ with minimum degree at least $`(n-1)/2`$. KD-Ore assumes $`d(u) + d(v) \ge n - 1`$ for non-adjacent $`u, v`$, and so contains Conjecture 7.8. Both are computer-assisted, reuse Estereg's method and are not formalised. We have not checked them.
- A. Garib, [Repla09/solved-conjectures, backbite-dirac](https://github.com/Repla09/solved-conjectures/tree/dd680f435556c50fff5f8797b1d3ab5552adb676/results/backbite-dirac) (27 Nov 2026). Its contents:
  - another asymptotic proof;
  - the cycle 2-opt step (our step (a)), and the crossing count of Fact 1 inside its Lemma 1;
  - a descent lemma: a Dirac spanning subgraph with connected $`R`$ forces connected $`R`$ for the supergraph;
  - a lifting lemma (Lemma 2), under stronger degree hypotheses than our Lemma 3 and Lift;
  - the exact case for Dirac graphs containing a spanning $`K_ {\lfloor n/2 \rfloor, \lceil n/2 \rceil}`$, which includes $`K_ {k,k}`$;
  - checks up to 11 vertices.

  We checked its descent lemma and its even-order bipartite argument and found them correct. We did not check the asymptotic part in detail.
- Estereg, [math-results/kazazi-backbite-conjecture](https://github.com/Estereg/math-results/tree/main/kazazi-backbite-conjecture) (27 Nov 2026, Lean formalization and revisions 28 Nov 2026). It gives a computer-assisted proof of Conjecture 7.8 and of its Ore form, formalised in Lean 4 along three routes. It has not been peer reviewed. Its contents, as far as they touch this note:
  - a crossing lemma for any pair of vertices with degree sum at least $`n`$, credited there to Flandrin, Li and Shu;
  - Proposition 4 (Proposition 3.4 of the paper), the closure lemma, proved through a Key Lemma that rests on certificates;
  - Lemma 9.1 (adjacent transposition, a hand proof), which is the case of Theorem 2 with a two-vertex middle block, for minimum degree at least $`n/2`$;
  - Lemma 9.2 (2-opt on paths, certificate-proved), which is the statement of Theorem 2 for minimum degree at least $`n/2`$;
  - Theorem A, Corollary B and the list of 11 block patterns that block a computer-free proof (Section 4);
  - the example `F?zew` (PROOF.md), and the parity remark (PROOF.md, §9.5).

  We read its written part and found no gap. Our tests of its key claims are summarised in the status box.

**Relation to this note.** The statement of Theorem 2 predates this note: it is Estereg's Lemma 9.2, for minimum degree at least $`n/2`$. Every result in Section 3 that concludes that $`R(G)`$ is connected now also follows from Estereg's theorem. Fact 1, step (a), the parity remark, the examples `F?zew` and `IpSAHG@Ag`, and the $`K_ {k,k}`$ case of Corollary 7 are earlier work, credited where they occur. What we found no earlier source for is limited to proofs that use no computer:

- a computer-free proof of Theorem 2, for Ore graphs and so also for minimum degree at least $`n/2`$, and in particular of its case (c4);
- computer-free proofs of (L1)–(L3) under the hypotheses that $`G`$ is Ore and $`d(w) \ge n/2`$, and of Theorem 4, including its versions with virtual edges;
- a computer-free proof of Theorem 5;
- a computer-free proof of Corollary 7 beyond the bipartite case.

Our search covered the sources above, arXiv and a general web search, made in early December 2026. Such a search cannot be exhaustive.

## Status

- **Conjecture 7.8 is not proved here.** It has a computer-assisted, Lean-formalised proof by Estereg (27–28 Nov 2026), which also covers the Ore form and has not been peer reviewed. We read its written part, found no gap and tested its key claims (status box). This note contributes computer-free proofs of some of the lemmas involved, most notably the Reversal Lemma, which is the 2-opt pattern of Estereg's list. A computer-free proof of Estereg's Proposition 4 for all Ore graphs, or equivalently of (L3) for all Ore graphs (Section 4), remains open as far as we know.
- **Not peer reviewed.** The proofs are written out in full. They were checked line by line by a second, independent AI-assisted pass (which also wrote `verify.py` from scratch), but no human referee has checked them.
- **Computer checks** (Section 5, file `results.txt`): explicit $`R(G)`$ for all Ore graphs with $`n \le 8`$; the proofs of Fact 1, Theorem 2, (L1) and (L3) executed step by step on all Ore graphs with $`n \le 7`$ and on samples up to $`n = 12`$; the case analyses of Theorems 4 and 5 checked transition by transition on all Ore graphs with $`n \le 7`$; Corollary 7 for $`n \le 10`$; certification of Corollary 8 for $`n \le 9`$. Computation cannot check the general case, so these checks support the proofs but do not replace them.
- Prepared with assistance from Claude (Anthropic). The results were found and first written up in an AI-assisted working session; this note is an independently refereed and re-verified version of them.
