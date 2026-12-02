# Questions 6.4 and 6.5 of arXiv:2611.39094 (wheels and whirls)

Status: not peer reviewed, prepared with assistance from Claude (Anthropic). The theorem was proved by one pass and checked by a second pass with its own enumeration program (`wheel_check.py`). This is a small result. The printed questions contain an index slip, and we prove the corrected statements, including the general value of $`\Delta`$.

**Source.** "Matroid minors: $`M(K_4)`$, $`U_{d,2d}`$, $`F_7`$ and $`F_7^*`$", [arXiv:2611.39094v1](https://arxiv.org/abs/2611.39094) (only version 1 exists). Jorge Ramírez Alfonsín is the submitting author.

## Definitions

For independent sets $`I_1, I_2`$ of a matroid $`M`$ with $`|I_1| = |I_2|`$, the paper sets

```math
D^M_{\{I_1,I_2\}} = \bigl\{\{J_1,J_2\} \subset \mathcal{I} : |J_1| = |J_2|,\ I_1 \cup I_2 = J_1 \cup J_2 \text{ as multisets}\bigr\}, \qquad \Delta^M_{\{I_1,I_2\}} = |D^M_{\{I_1,I_2\}}|.
```

- $`W_r`$ is the graphic matroid of the wheel with rim $`1, \dots, r`$ and hub $`r+1`$.
- The whirl $`\mathcal{W}^r`$ "is obtained from $`W_r`$ by declaring the set of edges of the cycle to be independent and leaving the remaining independent sets the same".

## The questions as printed

> **Question 6.4.** Let $`r \ge 3`$. Is it true that $`\Delta^{W_r}_{\{B_1,B_2\}}`$ equals $`2^r - 2`$ if $`d = r`$; $`2^{d-2}`$ or $`2^{d-1} - 2`$ if $`2 < d < r`$; $`2`$ if $`d = 2`$; and $`1`$ if $`d = 1`$, for any bases $`B_1, B_2`$ of $`W_r`$ with $`|B_1 \setminus B_2| = d > 0`$?
>
> **Question 6.5.** The same for the whirl, with values $`2^r - 1`$ ($`d = r`$), "$`2^{d-2}`$ or $`2^{d-1} - 1`$" ($`1 < d < r`$), and $`1`$ ($`d = 1`$).

**As printed, both are false.** Label rim vertices $`1, \dots, r`$ and the hub $`r+1`$.

- In $`W_4`$, take $`B_1 = \{12, 23, 34, 15\}`$ and $`B_2 = \{12, 25, 35, 45\}`$, so $`d = 3`$. Then $`\Delta = 4`$, while the printed formula allows only $`2^{1} = 2^{2} - 2 = 2`$. The four pairs are:
  - $`\{12,15,23,45 \mid 12,25,34,35\}`$
  - $`\{12,15,34,35 \mid 12,23,25,45\}`$
  - $`\{12,23,25,34 \mid 12,15,35,45\}`$
  - $`\{12,15,23,34 \mid 12,25,35,45\}`$
- In the whirl of rank 3:
  - $`B_1 = \{12, 23, 13\}`$ (the rim) and $`B_2 = \{12, 14, 34\}`$ give $`\Delta = 3`$;
  - $`B_1 = \{12,23,14\}`$ and $`B_2 = \{12,13,24\}`$ give $`\Delta = 2`$.

  The printed formula gives $`1`$ in both cases.

The middle cases also contradict the paper's own lower bound $`\Delta \ge 2^{d-1}`$ (its Lemma 2.5). The intended formulas are evidently shifted by one in the exponent. `wheel_check_output.txt` shows the printed middle case failing for every $`r \le 7`$ and every $`2 < d < r`$ (wheel) or $`1 < d < r`$ (whirl).

## The corrected statements are true

**Theorem.** Let $`B_1, B_2`$ be bases with $`|B_1 \setminus B_2| = d \ge 1`$. Write:

- $`C = B_1 \cap B_2`$, $`S = B_1 \triangle B_2`$ and $`D = E \setminus (B_1 \cup B_2)`$;
- $`R`$ for the rim;
- $`H`$ for the graph obtained from the wheel by deleting $`D`$ and contracting $`C`$, which has $`d+1`$ vertices and $`2d`$ edges.

Then:

- for the wheel, $`\Delta^{W_r}_{\{B_1,B_2\}} = 2^d - 2`$ if $`H \cong W_d`$ (possible only for $`d \ge 3`$), and $`2^{d-1}`$ otherwise;
- for the whirl, $`\Delta = 2^d - 1`$ if $`R \in \{B_1, B_2\}`$, or if $`C \subseteq R \subseteq B_1 \cup B_2`$ and $`H \cong W_d`$; otherwise $`\Delta = 2^{d-1}`$.

In particular:

- **Wheel:** $`\Delta \in \{2^{d-1}, 2^d - 2\}`$ for $`2 < d < r`$; $`\Delta = 2^r - 2`$ for $`d = r`$; $`2`$ for $`d = 2`$; $`1`$ for $`d = 1`$.
- **Whirl:** $`\Delta \in \{2^{d-1}, 2^d - 1\}`$ for $`1 < d < r`$; $`\Delta = 2^r - 1`$ for $`d = r`$; $`1`$ for $`d = 1`$.

Both values occur for every $`3 \le d < r`$. To get $`H \cong W_d`$, take $`C`$ to be $`r - d`$ consecutive rim edges and delete all but one spoke of the merged arc.

### Proof

1. **Reduction.** Elements of $`C`$ occur twice in the multiset, so they lie in both $`J_1`$ and $`J_2`$. Each element of $`S`$ lies in exactly one. Hence $`\Delta = \tau/2`$, where $`\tau`$ is the number of bases $`X`$ of $`N = M|(B_1\cup B_2)/C`$ whose complement $`S \setminus X`$ is also a basis. For the wheel, $`N = M(H)`$, and $`B_i \setminus C`$ are complementary spanning trees of the multigraph $`H`$.
2. **Structure of $`H`$.** Let $`h^*`$ be the vertex of $`H`$ containing the hub. The other vertices are arcs of rim vertices joined by contracted rim edges. The only edges of $`H - h^*`$ are rim edges between cyclically consecutive arcs. So $`H - h^*`$ is either:
   - (a) a cycle through all $`d`$ vertices, which happens if and only if $`C`$ contains no spoke and $`D`$ contains no rim edge, that is $`C \subseteq R \subseteq B_1 \cup B_2`$; or
   - (b) a linear forest.
3. **Peeling.** If a vertex $`v`$ has degree 2, every spanning tree uses exactly one of its two edges. So $`\tau(H) = 2\tau(H - v)`$, and $`H - v`$ again has complementary spanning trees.
4. **The wheel itself: $`\tau(W_d) = 2(2^d - 2)`$ for $`d \ge 2`$.** (For $`d = 2`$, $`W_2`$ is a hub joined to both ends of a double edge.)
   - In a pair of complementary spanning trees the rim cannot be monochromatic, so it splits into alternating runs of the two colours.
   - A vertex inside a run of one colour is isolated in the other tree, so its spoke is forced to have that other colour.
   - Each run must take its own tree's spoke at exactly one of its two endpoints. Runs and endpoints alternate around a cycle, which has exactly 2 perfect matchings.
   - So each of the $`2^d - 2`$ rim colourings extends in exactly 2 ways.
5. **Computing $`\tau(H)`$.**
   - *Case (b).* Induct on $`d`$; for $`d = 1`$, $`H`$ is a double edge and $`\tau = 2`$. For $`d \ge 2`$, $`\sum_{v \ne h^*}\deg v = 2d + e(H - h^*) \le 3d - 1`$, and every degree is at least 2. So some $`v \ne h^*`$ has degree 2, and peeling it stays in case (b). Hence $`\tau = 2^d`$.
   - *Case (a).* $`h^*`$ sends exactly $`d`$ edges to the cycle. If every cycle vertex receives exactly one, then $`H \cong W_d`$ and step 4 applies. Otherwise some cycle vertex receives none, so it has degree 2; peeling it gives case (b) with $`d - 1`$, so $`\tau = 2^d`$.
6. **The whirl.** Its bases are those of $`W_r`$ together with $`R`$. So $`N`$ is $`M(H)`$, with one extra basis $`R \setminus C`$ (the cycle of $`H - h^*`$) exactly when $`C \subseteq R \subseteq B_1\cup B_2`$.
   - The extra complementary pairs ($`R \setminus C`$ and its complement, in both orders) exist exactly when the star at $`h^*`$ is a spanning tree, that is when $`H \cong W_d`$. They add 2 to $`\tau`$.
   - If $`B_1 = R`$, contracting the arcs of $`B_2`$ turns the rim into a $`d`$-cycle, and each arc carries exactly one spoke of $`B_2`$. So $`H \cong W_d`$ and $`\Delta = (2(2^d-2)+2)/2 = 2^d - 1`$; for $`d = 1`$, $`\Delta = 1`$. $`\blacksquare`$

The case $`d = r`$ recovers the known counts of base-cobase sets of wheels and whirls (Andres, Hochstättler and Merkel, 2014; see also arXiv:2506.15049). The degree-2 peeling step is standard for bispanning graphs. What is new here is the value for general $`d`$, and the observation that the printed formulas are off by one in the exponent.

## Verification

`wheel_check.py` enumerates every pair of bases of $`W_r`$ and of the whirl for $`3 \le r \le 7`$. It computes $`\Delta`$ directly from the definition and compares the set of values for each $`d`$ with both the printed and the corrected formulas. The corrected sets match exactly in every case; the printed middle cases fail 25 times. It also reproduces the three examples above. Output: `wheel_check_output.txt`.

The first pass also checked, for $`r \le 7`$, that the predicted value, the case (a)/(b) and the test $`H \cong W_d`$ agree for every single pair, and confirmed $`\tau(W_d) = 2^{d+1} - 4`$ for $`d \le 10`$.

## Addendum: Conjecture 6.6 (partial; the computation has not been reproduced independently)

The paper's Conjecture 6.6 reads: "Up to isomorphism, the whirl $`\mathcal{W}^r`$ is the only matroid $`M = (E,\mathcal{B})`$ of rank $`r`$ with $`|E| = 2r`$ and $`\Delta^M_{\{B_1,B_2\}} = 2^r-1`$ for any bases $`B_1, B_2`$ with $`|B_1\setminus B_2| = r`$."

- **Read literally, it is false for every $`r`$, but only vacuously.** For example, $`U_{r,2r-1}\oplus U_{0,1}`$ (a loop added) has rank $`r`$ and $`2r`$ elements but no two disjoint bases, so the condition holds trivially. This was checked for $`r = 3, 4, 5`$. The intended statement, matching the authors' remarks about "3-pure" matroids, is that $`P(M) = 2^r-1`$ implies $`M \cong \mathcal{W}^r`$, where $`P(M)`$ is half the number of base-cobase sets.
- **Reduction (first pass, not refereed).** $`P`$ is odd only for connected matroids. A first pass also derived a 2-sum formula, which reduces the intended conjecture, by induction on rank, to a statement about 3-connected matroids: every 3-connected matroid of rank $`r`$ on $`2r`$ elements other than $`W_r`$ and $`\mathcal{W}^r`$ has $`P = 0`$ or $`P \ge 2^r`$.
- **$`r \le 5`$ (first pass only).** Using the published complete lists of small matroids, the first pass checked this 3-connected statement for $`r = 3, 4`$, confirming the authors' checks. For $`r = 5`$ it used Tutte's wheels-and-whirls theorem, under which every other 3-connected candidate is a single-element extension of a 3-connected 9-element matroid, and enumerated all such extensions. It found no 3-connected rank-5 matroid with $`1 \le P \le 33`$ other than $`W_5`$ ($`P = 30`$) and $`\mathcal{W}^5`$ ($`P = 31`$). If correct, this proves the intended conjecture for $`r \le 5`$, with $`r = 5`$ new. It is reported here as evidence only: we have not reproduced this computation independently, as we did for the theorem above.

## Prior work

arXiv shows only version 1. GitHub issue, pull request and code search for the arXiv number found nothing relevant, and neither did a web search, on 2 Dec 2026. The paper's Conjecture 6.6 (the whirl is the unique matroid of rank $`r`$ on $`2r`$ elements with $`\Delta = 2^r - 1`$ for all bases with $`|B_1 \setminus B_2| = r`$) is not addressed here.
