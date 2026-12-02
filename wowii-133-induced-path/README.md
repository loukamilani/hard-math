# Written on the Wall II, Conjecture 133: a proof when the path number is at most 8

Status: partial result. Not peer reviewed, prepared with assistance from Claude (Anthropic). The main theorem is computer-assisted. The certificates were produced by one search program (`drs2f.c`) and re-checked by a checker written separately from scratch (`vchk.c`). A further referee pass reviewed the checker and the logic and re-ran `verify.sh` on the published files.

## The conjecture

[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean) states WOWII Conjecture 133 (E. DeLaViña, *Written on the Wall II*, conjectures of Graffiti.pc) and marks it `research open`:

> For a simple connected graph $`G`$ (with at least 2 vertices), $`\operatorname{path}(G) \ge \operatorname{rad}(G) + l(G)^{cC_4(G)}`$.

Here:

- $`\operatorname{path}(G)`$ is the number of vertices of a largest induced path;
- $`l(G)`$ is the average over vertices $`v`$ of $`\alpha(G[N(v)])`$, the independence number of the neighbourhood;
- $`cC_4(G)`$ is $`0`$ if $`G`$ contains a 4-cycle (not necessarily induced) and $`1`$ otherwise.

So the conjecture has two halves:

- if $`G`$ contains a 4-cycle: $`\operatorname{path} \ge \operatorname{rad} + 1`$;
- if $`G`$ is $`C_4`$-free: $`\operatorname{path} \ge \operatorname{rad} + l`$.

## Results

**Theorem 1.** For every connected graph, $`\operatorname{path} \ge \operatorname{diam} + 1 \ge \operatorname{rad} + 1`$. In particular, the 4-cycle half of Conjecture 133 holds.

**Theorem 2.** The conjecture holds for every connected $`C_4`$-free graph with $`l \le 2`$.

**Theorem 3 (computer-assisted).** The conjecture holds for every connected graph $`G`$ with $`\operatorname{path}(G) \le 8`$.

**Corollary.** A counterexample, if one exists, is $`C_4`$-free and has $`\operatorname{path} \ge 9`$ and $`l > (\operatorname{path}-1)/2 \ge 4`$. The bound on $`l`$ holds because $`l \le (P-1)/2`$, with $`P = \operatorname{path}`$, would give $`\operatorname{rad} + l \le (P+1)/2 + (P-1)/2 = P`$ by Fact F3 below.

The general $`C_4`$-free case remains open.

---

## Proofs

Throughout, $`G`$ is connected with $`n \ge 2`$ vertices. We write $`a(v) = \alpha(G[N(v)])`$, $`\operatorname{suma}(G) = \sum_v a(v) = n\,l(G)`$, $`P = \operatorname{path}(G)`$ and $`r = \operatorname{rad}(G)`$.

### Theorem 1

Take $`u, w`$ with $`d(u,w) = \operatorname{diam}`$ and a shortest $`u`$–$`w`$ path. A shortest path is induced, because a chord would give a shorter path. So $`P \ge \operatorname{diam} + 1 \ge r + 1`$. $`\blacksquare`$

### $`C_4`$-free basics

**Lemma 2.** If $`G`$ is $`C_4`$-free, then two distinct vertices have at most one common neighbour. Hence:

- each $`G[N(v)]`$ is a matching plus isolated vertices, and $`a(v) = d(v) - t(v)`$, where $`t(v)`$ is the number of triangles at $`v`$;
- $`\operatorname{suma}(G) = 2|E| - 3\,\#\text{triangles}`$;
- for $`W \subseteq V`$, $`\rho_G(W) := \operatorname{suma}(G) - \operatorname{suma}(G-W)`$ equals $`2\,\#\{\text{edges meeting } W\} - 3\,\#\{\text{triangles meeting } W\}`$.

**Lemma 3.** If $`G`$ is $`C_4`$-free and $`d(v) \ge 3`$, then $`P \ge \operatorname{ecc}(v) + 2`$.

*Proof.* Let $`e = \operatorname{ecc}(v)`$ and let $`v = x_0, x_1, \dots, x_e`$ be a shortest path. The vertices $`v`$ and $`x_1`$ have at most one common neighbour, so some $`y \in N(v)\setminus\{x_1\}`$ is not adjacent to $`x_1`$. For $`i \ge 3`$, $`d(y, x_i) \ge i - 1 \ge 2`$. Also $`y \not\sim x_2`$, since otherwise $`x_1`$ and $`y`$ would be two common neighbours of the non-adjacent pair $`v, x_2`$. So $`y, x_0, \dots, x_e`$ is an induced path on $`e + 2`$ vertices. $`\square`$

**Proof of Theorem 2.** If $`\Delta \ge 3`$, Lemma 3 gives $`P \ge r + 2 \ge r + l`$. If $`\Delta \le 2`$, then $`G`$ is a path or a cycle other than $`C_4`$:

- for $`P_n`$ with $`n \ge 3`$: $`l = 2 - 2/n`$ and $`\lfloor n/2\rfloor + 2 \le n`$;
- for $`C_3`$: $`1 + 1 \le 2`$;
- for $`C_n`$ with $`n \ge 5`$: $`l = 2`$, $`P = n - 1`$, and $`\lfloor n/2\rfloor + 2 \le n - 1`$;
- $`P_2`$ is immediate. $`\blacksquare`$

### Two facts from the literature

- **F3 (Erdős–Saks–Sós, J. Combin. Theory Ser. B 41 (1986), Thm 2.1, credited there to F. Chung).** Every connected graph of radius $`r`$ has an induced path on at least $`2r - 1`$ vertices.
- **F4 (Fajtlowicz, "A characterization of radius-critical graphs", J. Graph Theory 12 (1988); the consequence below is stated in Zhan, arXiv:2610.30165).** Every connected graph of radius $`r`$ contains an induced $`r`$-ciliate $`C_{2t,\,r-t}`$ for some $`1 \le t \le r`$. This is a cycle $`C_{2t}`$ with a pendant path of length $`r - t`$ at every cycle vertex; for $`t = 1`$ it is the path $`P_{2r}`$.
  - Consequence: if $`G`$ is $`C_4`$-free and has no induced $`P_{2r}`$, then $`t \ge 3`$.
  - For $`r = 3`$ this gives an induced $`C_6`$; for $`r = 4`$ it gives an induced $`C_8`$ or an induced $`C_{6,1}`$ ($`C_6`$ with a pendant edge at each vertex).
  - We could not consult Fajtlowicz's paper directly. F4 was checked by computer on all connected graphs with $`n \le 8`$ and all connected $`C_4`$-free graphs with $`n \le 12`$.

### Lemma A

**Lemma A.** If $`G`$ is connected, $`C_4`$-free, has no induced $`P_6`$ and has radius 3, then $`G \cong C_6`$.

*Proof.* By F4 there is an induced cycle $`C = c_0c_1\cdots c_5`$ (indices mod 6). Let $`A`$ be the set of vertices off $`C`$ with a neighbour on $`C`$, and $`D`$ the rest.

1. Each $`x \in A`$ has exactly the two neighbours $`c_i, c_{i+3}`$ on $`C`$:
   - With a single neighbour $`c_i`$, the path $`x c_i c_{i+1} c_{i+2} c_{i+3} c_{i+4}`$ is an induced $`P_6`$.
   - Two neighbours at cycle distance 2 give a $`C_4`$, so the possible pairs are $`\{c_i, c_{i+1}\}`$ and $`\{c_i, c_{i+3}\}`$; a third neighbour is at distance 2 from one of these.
   - For $`\{c_i, c_{i+1}\}`$, the path $`x c_{i+1} c_{i+2} c_{i+3} c_{i+4} c_{i+5}`$ is an induced $`P_6`$.
2. For each $`i \in \{0,1,2\}`$, at most one $`x_i \in A`$ is adjacent to both $`c_i`$ and $`c_{i+3}`$, since two would form a $`C_4`$. $`A`$ is independent, since $`x_i \sim x_j`$ would close a $`C_4`$ through two adjacent cycle neighbours.
3. Every vertex of $`D`$ has a neighbour in $`A`$. Otherwise there is some $`z`$ at distance 3 from $`C`$, with $`z \sim y \sim x_i`$, and $`z\,y\,x_i\,c_i\,c_{i+1}\,c_{i+2}`$ is an induced $`P_6`$.
4. The sets $`D_i = N(x_i) \cap D`$ are pairwise nested. Otherwise take $`y \in D_i\setminus D_j`$, $`y' \in D_j\setminus D_i`$, and adjacent cycle vertices $`u \sim x_i`$, $`u' \sim x_j`$. If $`y \not\sim y'`$, then $`y\,x_i\,u\,u'\,x_j\,y'`$ is an induced $`P_6`$. If $`y \sim y'`$, then $`y'\,y\,x_i\,c_i\,c_{i-1}\,c_{i-2}`$ is an induced $`P_6`$.
5. If $`A \ne \emptyset`$, choose a present $`x_i`$ with $`D_i = D`$ (any present $`x_i`$ if $`D = \emptyset`$). Then $`\operatorname{ecc}(c_i) \le 2`$:
   - $`c_{i\pm1}`$ and $`c_{i\pm2}`$ are reached along the cycle;
   - $`c_{i+3}`$ and all of $`D`$ are reached through $`x_i`$;
   - every other $`x_j`$ is reached through $`c_{i+1}`$ or $`c_{i-1}`$.

   This contradicts radius 3. So $`A = \emptyset`$ and $`G = C_6`$. $`\square`$

### Lemma B (certificate lemma)

Fix:

- an integer $`p`$ and a bound $`K`$;
- a root graph $`R`$;
- a finite set $`\mathcal{X}`$ of excluded graphs;
- optionally, an anchor (then $`R`$ is the anchor).

Let $`\mathcal{C}`$ be the class of connected $`C_4`$-free graphs with no induced $`P_{p+1}`$, no induced member of $`\mathcal{X}`$ and, when anchored, an induced copy of $`R`$. The claim to prove is $`\operatorname{suma} \le Kn`$ on $`\mathcal{C}`$.

Suppose $`R`$ is an induced subgraph of every minimal counterexample, and there is a finite list $`\mathcal{S}`$ of graphs $`H`$, each with a nonempty $`W_H \subseteq V(H)`$, such that $`R \in \mathcal{S}`$ and:

- **(C2)** for every $`H \in \mathcal{S}`$ with no induced member of $`\mathcal{X}`$, one of the following holds:
  - $`W_H = V(H)`$ and $`\operatorname{suma}(H) \le K|V(H)|`$;
  - $`W_H \ne V(H)`$ and $`\rho_H(W_H) \le K|W_H|`$. When anchored, $`H - W_H`$ must also be connected and contain $`R`$.
- **(C3)** for every $`H \in \mathcal{S}`$ and every $`S \subseteq V(H)`$ with $`S \cap W_H \ne \emptyset`$: if $`H + z`$ (a new vertex $`z`$ with $`N(z) = S`$) is $`C_4`$-free and has no induced $`P_{p+1}`$ through $`z`$, then $`H + z`$ is isomorphic to a member of $`\mathcal{S}`$.

Then $`\operatorname{suma} \le Kn`$ on $`\mathcal{C}`$.

*Proof.*

1. Let $`G`$ be a counterexample with $`n`$ minimal. For every nonempty proper $`W`$ with $`G - W \in \mathcal{C}`$, $`\rho_G(W) \ge K|W| + 1`$. In the unanchored case this holds for every nonempty proper $`W`$: the components of $`G - W`$ lie in $`\mathcal{C}`$ and are smaller, and suma is additive over components.
2. Let $`H \in \mathcal{S}`$ be an induced subgraph of $`G`$ with $`|V(H)|`$ maximal; $`R`$ qualifies. Since $`G`$ has no induced member of $`\mathcal{X}`$, neither does $`H`$.
3. Suppose no vertex of $`W_H`$ has a neighbour outside $`H`$.
   - If $`W_H = V(H)`$, then $`H = G`$ by connectivity, and $`\operatorname{suma}(G) \le Kn`$, a contradiction.
   - Otherwise every edge and triangle meeting $`W_H`$ lies in $`H`$, so $`\rho_G(W_H) = \rho_H(W_H) \le K|W_H|`$ by Lemma 2.
   - Also $`G - W_H \in \mathcal{C}`$: it inherits the forbidden-subgraph conditions and contains $`R`$. It is connected, because every vertex outside $`H`$ first reaches $`H`$ at a vertex outside $`W_H`$, and $`H - W_H`$ is connected. This contradicts step 1.
4. So some $`z \notin V(H)`$ is adjacent to some $`w \in W_H`$. Then $`G[V(H)\cup\{z\}] = H + (N(z)\cap V(H))`$ is $`C_4`$-free and has no induced $`P_{p+1}`$ at all. By (C3) it is isomorphic to a member of $`\mathcal{S}`$, contradicting the maximality of $`H`$. $`\blacksquare`$

### Theorem C (the certificates)

All graphs below are connected and $`C_4`$-free.

| Name | Statement | Root | States | File |
|---|---|---|---|---|
| X5 | no induced $`P_5`$ $`\Rightarrow`$ $`\operatorname{suma} \le 2n`$ | $`K_1`$ | 10 | `certificates/X5_noP5_K2.txt` |
| X7 | no induced $`P_7`$ $`\Rightarrow`$ $`\operatorname{suma} \le 3n`$ | $`K_1`$ | 207 | `certificates/X7_noP7_K3.txt` |
| X8 | no induced $`P_8`$ $`\Rightarrow`$ $`\operatorname{suma} \le 4n`$ | $`P_7`$ (valid by X7) | 940 | `certificates/X8_noP8_K4.txt` |
| X9 | no induced $`P_9`$ $`\Rightarrow`$ $`\operatorname{suma} \le 4n`$ | $`P_8`$ (valid by X8) | 39,486 | `certificates/X9_noP9_K4.txt` |
| Q1 | no induced $`P_8`$, contains $`C_{6,1}`$ $`\Rightarrow`$ $`\operatorname{suma} \le 3n`$ | $`C_{6,1}`$ | 402 | `certificates/Q1_noP8_C61_K3.txt` |
| Q3 | no induced $`P_8`$, contains $`C_8`$, no induced $`G_{13}`$ $`\Rightarrow`$ $`\operatorname{suma} \le 3n`$ | $`C_8`$ | 511 | `certificates/Q3_noP8_C8_K3.txt` |

Each certificate line is `graph6  W_H (hex bitmask)  number of children`. The roots are valid because a minimal counterexample to X8 has $`\operatorname{suma} > 4n \ge 3n`$, so by X7 it contains an induced $`P_7`$; likewise for X9 and X8. In the anchored cases the root is the anchor.

$`G_{13}`$ is the graph with graph6 string ``L?a?_`IIQICo{?`` and edges 0-4, 0-5, 0-12, 1-8, 1-10, 1-12, 2-9, 2-11, 2-12, 3-6, 3-7, 3-12, 4-8, 4-9, 5-10, 5-11, 6-8, 6-11, 7-9 and 7-10. It has $`\operatorname{suma} = 40 > 39`$ and radius 2. It is the only state in the Q3 certificate that fails (C2), and it is excluded from the Q3 class. Without that exclusion Q3 would be false, since $`G_{13}`$ itself is a counterexample.

**Radius lemma (RL).** Every $`C_4`$-free graph with no induced $`P_8`$ that contains an induced $`G_{13}`$ has radius at most 2. In fact vertex 12 of $`G_{13}`$ has eccentricity at most 2.

*Proof.* Suppose a vertex is at distance 3 from vertex 12, and take a shortest path $`12 = p_0, p_1, p_2, p_3`$. Add to $`G_{13}`$ the at most three path vertices outside it, in order. Each added vertex is adjacent to an earlier one, and in the induced subgraph the distance from vertex 12 is still 3. `radius_lemma.py` enumerates every $`C_4`$-free, $`P_8`$-free extension of $`G_{13}`$ by up to 4 vertices, each adjacent to an earlier vertex. There are 1, 1, 2, 4 and 10 of them, by number of added vertices, and in all of them every vertex is within distance 2 of vertex 12. $`\square`$

### Proof of Theorem 3

By Theorem 1 we may assume $`G`$ is $`C_4`$-free, and by Theorem 2 that $`l > 2`$. Then X5 gives $`P \ge 5`$.

- **$`P = 5`$.** F3 gives $`r \le 3`$, and X7 gives $`l \le 3`$. If $`r \le 2`$, then $`r + l \le 5`$. If $`r = 3`$, Lemma A gives $`G = C_6`$ with $`l = 2`$, which is excluded.
- **$`P = 6`$.** F3 gives $`r \le 3`$, and X7 gives $`l \le 3`$.
- **$`P = 7`$.** F3 gives $`r \le 4`$, and X8 gives $`l \le 4`$, which suffices when $`r \le 3`$. If $`r = 4`$, then $`G`$ has no induced $`P_8 = P_{2r}`$, so by F4 it contains an induced $`C_{6,1}`$ or $`C_8`$.
  - With $`C_{6,1}`$, Q1 gives $`l \le 3`$.
  - With $`C_8`$, $`G`$ contains no induced $`G_{13}`$ (by RL, since $`r = 4`$), so Q3 gives $`l \le 3`$.

  In both cases $`r + l \le 7`$.
- **$`P = 8`$.** F3 gives $`r \le 4`$, and X9 gives $`l \le 4`$. $`\blacksquare`$

---

## Verification

Run `./verify.sh`; it needs gcc, Python 3 and nauty. Its output is in `verify_output.txt`. It does the following:

1. It compiles and runs `vchk.c` on each certificate. For every state $`H`$, `vchk` checks:
   - $`H`$ is connected and $`C_4`$-free, and contains the anchor if there is one;
   - (C2), with suma recomputed by brute force (maximum independent sets of the neighbourhoods, without using Lemma 2);
   - when anchored, that $`H - W_H`$ is connected and contains the anchor;
   - that $`H`$ has no induced $`P_{p+1}`$; this check is skipped for X9 for speed, and Lemma B does not need it.

   It then enumerates by brute force every $`S`$ with $`S \cap W_H \ne \emptyset`$ for which $`H + z`$ is $`C_4`$-free with no induced $`P_{p+1}`$ through $`z`$, and prints each such child.
2. It confirms with `nauty-labelg` that every child and the root are isomorphic to states of the certificate, which is (C3).
3. It runs the radius lemma and a sanity check of Lemma A: on all connected $`C_4`$-free graphs with $`n \le 10`$, radius $`\ge 3`$ together with no induced $`P_6`$ occurs only for $`C_6`$.

`drs2f.c` is the search program that produced the certificates. It is included for reproducibility but is not needed for verification.

## What remains

The open case is $`C_4`$-free graphs with $`\operatorname{path} \ge 9`$.

- The same method would next need:
  - X10: no induced $`P_{10}`$ $`\Rightarrow`$ $`\operatorname{suma} \le 5n`$;
  - three anchored searches with $`K = 4`$ for radius 5, anchored at $`C_{10}`$, $`C_{8,1}`$ and $`C_{6,2}`$.
- A partial run of X10 reached about 1.9 million states without finishing, and the number of states was still growing.
- A proof for all path numbers seems to need a new idea, for example a bound of the form $`\operatorname{path} \ge 2l - 1`$ when $`l`$ is large.

## Prior work

- Formal Conjectures marks Conjecture 133 `research open`.
- We found no other work on it. The searches covered the formal-conjectures history, GitHub, and the web; recent WOWII papers such as arXiv:2608.01396 and arXiv:2609.19195 treat other conjectures.
- To our knowledge, Theorems 1–3 are new as statements about Conjecture 133. Theorem 1 and Lemma 3 are elementary.
