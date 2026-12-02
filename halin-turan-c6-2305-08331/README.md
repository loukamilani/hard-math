# The Halin Turán number of the 6-cycle: Conjecture 1 of arXiv:2305.08331 is false, and the exact value

Status: not peer reviewed, prepared with assistance from Claude (Anthropic). The counterexamples were found by one pass. A second pass verified them with its own program (`halin_check.py`), testing for 6-cycles in two independent ways, and re-ran the exhaustive search for small orders. The exact value (Theorem 2 below) is computer-assisted. A first pass found it with two implementations of its own. The second pass then re-derived the key recursion, re-implemented the automaton and the optimisation independently, and re-checked every lower-bound graph.

**Main result (Theorem 2).** For every $`n \ge 40`$,

```math
\mathrm{ex}_H(n, C_6) = \Bigl\lfloor \frac{5n-11}{3} \Bigr\rfloor,
```

so $`\mathrm{ex}_H(n,C_6)/n \to 5/3`$, the same constant as for $`C_4`$. Exact values for $`n < 40`$ are given below.

**Source.** A. Paulos, "On the Halin Turán number of short cycles", [arXiv:2305.08331](https://arxiv.org/abs/2305.08331) (v1 May 2023, v3 Dec 2023). Published in *Journal of AppliedMath* 1(4) (2023), doi:10.59400/jam.v1i4.232.

## The conjecture

A **Halin graph** $`H = T \cup C`$ is built from a tree $`T`$ in which every non-leaf has degree at least 3. The tree is embedded in the plane, and a cycle $`C`$ through all its leaves is added so that $`H`$ stays planar. The **Halin Turán number** $`\mathrm{ex}_H(n, F)`$ is the maximum number of edges of an $`n`$-vertex Halin graph containing no copy of $`F`$ as a subgraph. The paper determines $`\mathrm{ex}_H(n, C_4)`$ exactly, then states:

> **Conjecture 1.** For $`n \ge 21`$, $`\mathrm{ex}_H(n, C_6) \le \frac85(n-1)`$.

Since a Halin graph with $`\ell`$ leaves has $`(n-1) + \ell`$ edges, the conjecture says that every $`C_6`$-free Halin graph has at most $`\frac35(n-1)`$ leaves.

## Counterexamples

**The smallest one, $`n = 32`$.** Take the plane tree whose vertices, in preorder, have child counts

```
3,0,0,2,0,2,2,0,2,0,0,3,3,0,0,0,2,2,2,0,0,0,2,0,2,0,0,4,0,0,0,0
```

and join its 19 leaves in preorder by a cycle. The resulting Halin graph has 32 vertices and $`31 + 19 = 50`$ edges, but $`\frac85\cdot 31 = 49.6`$. It contains no 6-cycle.

**An infinite family $`H_m`$, for $`m \ge 2`$.** Take a root $`r`$ with $`2m`$ children that alternate between two kinds of branch:

- an $`S_4`$ branch: a vertex with 4 leaf children;
- an $`X`$ branch, an 11-vertex tree with edges $`x\text{–}y`$, $`x\text{–}z`$, $`y\text{–}y_1`$, $`y\text{–}p_3`$, $`y_1\text{–}p_1`$, $`y_1\text{–}p_2`$, $`z\text{–}p_4`$, $`z\text{–}z_1`$, $`z_1\text{–}p_5`$, $`z_1\text{–}p_6`$, whose leaves in plane order are $`p_1, \dots, p_6`$.

Then $`n = 16m + 1`$, the tree has $`10m`$ leaves, and

```math
e(H_m) = 26m = \tfrac{13}{8}(n-1) > \tfrac85(n-1).
```

For $`m = 2`$ this gives 33 vertices and 52 edges, against the conjectured bound 51.2.

**Why $`H_m`$ has no 6-cycle.** Every cycle is of one of three kinds.

- **(a) Inside one branch**, using the branch's tree edges and the cycle edges between its leaves.
  - In an $`S_4`$ branch these cycles have lengths 3, 4, 5.
  - An $`X`$ branch is outerplanar, and its inner faces form a path with face lengths 3, 4, 5, 4, 3. Its cycles correspond to runs of consecutive faces, so their lengths are $`\{3,4,5,7,8,9,10,11\}`$.
- **(b) Avoiding $`r`$ but not inside one branch.** Consecutive branches are joined by a single edge of $`C`$, so such a cycle runs through all $`2m`$ branches. Its length is at least $`2m\cdot 3 \ge 12`$.
- **(c) Through $`r`$, via children $`a`$ and $`b`$.** The length is $`3 + |P| + |P'| + \sum(\lambda + 1)`$, where:
  - $`P`$ and $`P'`$ are paths from $`a`$ and $`b`$ to boundary leaves of their branches;
  - the sum runs over the $`g`$ branches strictly between, and $`\lambda \ge 2`$ is the length of the crossing path inside such a branch.

  So the length is at least $`5 + 3g`$, and 6 would need $`g = 0`$, i.e. adjacent branches. Adjacent branches are one $`S_4`$ and one $`X`$. From $`x`$ to $`p_1`$ or $`p_6`$ the distance is 3, so the length is at least $`3 + 1 + 3 = 7`$. $`\blacksquare`$

**Denser examples.** The first pass also found these, both superseded by Theorem 2 below:

- a root with $`m`$ children, each a vertex carrying the three branches $`S_4, X, S_4`$, giving $`e = \frac{18}{11}(n-1)`$;
- a $`C_6`$-free Halin graph with 73 vertices and 118 edges.

So the constant is at least $`1.638\ldots`$. Theorem 2 below shows it is exactly $`5/3`$; the 73-vertex example is extremal.

## Exact values for small $`n`$

An exhaustive search over all plane trees without degree-2 vertices gives the following (`halin2.c`). There is no $`C_6`$-free Halin graph at all for $`n \le 20`$ or for $`n = 23`$. The first pass cross-checked this search against an unpruned brute force (`halin.c`) for $`n \le 23`$, and the second pass re-ran it for $`n \le 27`$ (`halin2_rerun_n6_27.txt`). The values for $`24 \le n \le 32`$ are from the first pass's run (`halin2_summary_n20_32.txt`).

| $`n`$ | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $`\mathrm{ex}_H(n, C_6)`$ | 32 | 33 | none | 36 | 38 | 39 | 41 | 43 | 44 | 46 | 48 | 50 |
| $`\frac85(n-1)`$ | 32 | 33.6 | 35.2 | 36.8 | 38.4 | 40 | 41.6 | 43.2 | 44.8 | 46.4 | 48 | 49.6 |

So the conjectured bound holds for $`21 \le n \le 31`$, is attained at $`n = 21`$ and $`n = 31`$, and first fails at $`n = 32`$.

## Verification

`halin_check.py` does the following:

- builds the $`n = 32`$ witness from its preorder child counts and the family $`H_m`$ for $`2 \le m \le 8`$;
- checks that each tree has no vertex of degree 2 and that each graph is planar;
- checks that the edge count equals $`n - 1`$ plus the number of leaves;
- tests for 6-cycles with its own depth-first search, which correctly finds one in the wheel $`W_6`$;
- repeats the test with networkx's `simple_cycles`. The cycle lengths up to 8 present are $`\{3,4,5,7,8\}`$ in every case.

Its output is in `halin_check_output.txt`. Explicit edge lists and graph6 strings are in `counterexamples.txt`.

## The exact value

**Theorem 2.** For every $`n \ge 40`$, a $`C_6`$-free Halin graph on $`n`$ vertices has at most $`\lfloor(2n-8)/3\rfloor`$ leaves, and this is attained. Hence $`\mathrm{ex}_H(n,C_6) = \lfloor(5n-11)/3\rfloor`$. For smaller $`n`$:

- $`n = 4, 5`$: the values are 6 and 8 ($`K_4`$ and the wheel $`W_4`$);
- $`6 \le n \le 20`$ and $`n = 23`$: no $`C_6`$-free Halin graph exists;
- $`21 \le n \le 39`$:

| $`n`$ | 21 | 22 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $`\mathrm{ex}_H(n,C_6)`$ | 32 | 33 | 36 | 38 | 39 | 41 | 43 | 44 | 46 | 48 | 50 | 52 | 53 | 54 | 56 | 58 | 60 | 62 |

These equal $`\lfloor(5n-11)/3\rfloor`$ except at $`n = 21, 32, 33, 38, 39`$, where they are one larger. They agree with the exhaustive search for $`n \le 32`$; the first pass also extended that search to $`n = 33, 34`$.

### Proof

Root the tree $`T`$ at an internal vertex $`r`$. Then $`r`$ has at least 3 children and every other internal vertex at least 2, the children are ordered by the embedding, and the leaves in preorder form the outer cycle $`C`$.

For a vertex $`u`$ with children $`c_1, \dots, c_k`$, the **branch** $`B_u`$ is $`T_u`$ together with the edges of $`C`$ between consecutive leaves of $`T_u`$. Its ports are $`u`$, its leftmost leaf $`L(u)`$ and its rightmost leaf $`R(u)`$. Let $`A_u`$, $`B_u`$, $`D_u`$ be the sets of lengths of paths in the branch from $`u`$ to $`L(u)`$, from $`u`$ to $`R(u)`$, and from $`L(u)`$ to $`R(u)`$. For a leaf all three are $`\{0\}`$.

1. **Structure.** $`B_u - u`$ is the union of the branches $`B_{c_i}`$ joined in a chain by the edges $`e_i = R(c_i)L(c_{i+1})`$, each of which is a bridge of $`B_u - u`$. Removing the root's closing edge $`e^* = R(c_k)L(c_1)`$ leaves $`B_r`$.
2. **Cycles.** Every cycle either contains $`e^*`$, or contains some internal $`u`$ and lies in $`B_u`$. In the second case, take $`B_u`$ minimal. Then the cycle uses edges $`uc_i`$ and $`uc_j`$ with $`i < j`$, and has length

   ```math
   2 + (j-i) + b + d_{i+1} + \dots + d_{j-1} + a, \qquad b \in B_{c_i},\ d_m \in D_{c_m},\ a \in A_{c_j}.
   ```

   A cycle through $`e^*`$ has length $`1 + D_r`$.
3. **Recursion.** The same bridge argument gives the following, where sums of sets are sumsets:

   ```math
   A_u = \bigcup_j\Bigl[j + D_{c_1}+\dots+D_{c_{j-1}} + A_{c_j}\Bigr], \qquad
   D_u = \Bigl[(k-1) + \sum_m D_{c_m}\Bigr] \cup \bigcup_{i<j}\Bigl[(i-1) + \sum_{m<i}D_{c_m} + A_{c_i} + 2 + B_{c_j} + \sum_{m>j} D_{c_m} + (k-j)\Bigr],
   ```

   and $`B_u`$ is the mirror image of $`A_u`$. For a path from $`L(u)`$ to $`R(u)`$ through $`u`$, the two halves must use disjoint bridges, which forces $`i < j`$.
4. **Criterion.** By steps 2 and 3, $`H`$ is $`C_6`$-free if and only if no internal $`u`$ has a cycle of length 6 of the form in step 2, and $`5 \notin D_r`$.
5. **Finiteness.** All terms are nonnegative. So the type $`\tau(u) = (A_u \cap [0,3],\ B_u\cap[0,3],\ D_u\cap[0,4])`$, and every test in step 4, depend only on the types of the children.
6. **Automaton.** Scan the children of $`u`$ from left to right, keeping a state with these components:
   - the lengths of $`u`$–$`L(c_1)`$ paths, capped at 4;
   - the lengths of $`u`$–$`R(c_j)`$ paths, capped at 4;
   - the lengths of $`L(c_1)`$–$`R(c_j)`$ paths that avoid $`u`$, and of those that pass through $`u`$, each capped at 5;
   - $`\min(j,3)`$.

   Adding a child of type $`t`$ updates the state by the recursion in step 3. The child is rejected exactly when it closes a 6-cycle through $`u`$. Closing the state gives $`\tau(u)`$, and at the root one checks $`5 \notin D_r`$.

   Starting from the leaf type, the closure has exactly **73 types and 505 states**. Of the 36,865 pairs (state, type), 16,532 are $`C_6`$-free transitions.
7. **Upper bound.** Give each leaf weight $`+1`$ and each internal vertex weight $`-2`$, so that the total is $`3L - 2n`$. Run a max-plus dynamic programme over the automaton, indexed by the size class $`\min(\text{size}, 39)`$. Its fixpoint converges, which shows there is no pumpable gain in the top class. It gives the exact maximum for each $`n \le 39`$ (the table above), and $`3L - 2n \le -8`$ for every $`n \ge 40`$. Since $`L`$ is an integer, $`L \le \lfloor(2n-8)/3\rfloor`$.
8. **Lower bound.**
   - Explicit $`C_6`$-free Halin graphs with $`\lfloor(2n-8)/3\rfloor`$ leaves for every $`40 \le n \le 72`$ (`witnesses_n4_72.txt`).
   - For $`n \ge 73`$: each residue class mod 12 has a base graph from that list containing a non-root vertex $`w`$ and a proper descendant $`x`$ of the same type, with $`|T_w| - |T_x| = 12`$ and 8 more leaves. Replacing $`T_x`$ by a copy of $`T_w`$ keeps the graph $`C_6`$-free, by step 5, and adds 12 vertices and 8 leaves. Iterating this covers every larger $`n`$.
   - An explicit family: with $`C_2`$ a vertex with two leaves, $`S_4`$ a vertex with four leaves, $`X`$ the 11-vertex branch above, and $`Y = (C_2, \text{leaf})`$, put $`P_1 = (X, S_4)`$, $`P_{i+1} = ((S_4, P_i), S_4)`$, and $`G_m = (((P_m, Y), \text{leaf}), \text{leaf}, \text{leaf})`$. It has $`n = 12m+16`$ vertices and $`(5n-11)/3`$ edges.

$`\blacksquare`$

The face form of the statement: each tree edge lies on two inner faces and each outer edge on one, so $`3L - 2n = -2 - \sum_F(|F|-4)`$ over inner faces. Theorem 2 says that $`\sum_F(|F|-4) \ge 6`$ for $`n \ge 40`$.

### Verification of Theorem 2

- `exact_value.py`, with `auto_lib.py`, is the second pass's own implementation of steps 5–7. It reproduces the counts 73, 505 and 16,532, the table for $`n \le 39`$, and the bound $`-8`$ for $`n \ge 40`$ (`exact_value_output.txt`).
- `witness_check.py` checks every witness for $`n \le 72`$ and the family $`G_m`$ for $`m \le 6`$ with the independent 6-cycle search of `halin_lib.py` and a planarity test (`witness_check_output.txt`).
- `pump_check.py` finds the 12 equal-type pairs with `auto_lib.py`, rebuilds the 1-, 2- and 3-fold pumps of each base graph and checks them directly (`pump_check_output.txt`).
- The first pass, independently of these:
  - built a second automaton from explicit representative graphs and brute-force path and cycle enumeration, with no set algebra; it agrees on all 36,865 pairs;
  - matched the automaton's counts of $`C_6`$-free trees against the exhaustive search for every $`n \le 34`$;
  - reproduced Paulos's Theorem 3 for $`C_4`$ ($`16 \le n \le 60`$) with the same method;
  - wrote out and checked an explicit integer certificate for the upper bound.

### Longer cycles (first pass only)

The first pass applied the same method to $`C_8`$. It reports $`\mathrm{ex}_H(n, C_8) = \lfloor(5n-17)/3\rfloor - [n \bmod 18 \in \{3,4,7,10\}]`$ for $`n \ge 83`$, again with constant $`5/3`$. The automaton has 1,193 types and 8,824 states, and the report comes with a checked certificate and 201 witnesses. It also has uncertified numerical evidence that the constant is $`5/3`$ for $`C_{10}`$. We have not reproduced the $`C_8`$ and $`C_{10}`$ computations independently, so they are reported here only as evidence. This suggests that $`\mathrm{ex}_H(n, C_{2k}) = \frac53 n + O(1)`$ for every $`k \ge 2`$.

## Effect on the paper

The paper's proved results, its Theorem 3 on $`\mathrm{ex}_H(n, C_4)`$ among them, are not affected. Only Conjecture 1 fails.

## Prior work

We found no work that addresses this conjecture:

- OpenAlex and Semantic Scholar list no citing works.
- No later arXiv paper on Halin Turán numbers turned up, and a web search found nothing.
- GitHub issue, pull request and code searches for the arXiv number and "Halin Turán" found nothing relevant.
- The conjecture is not listed on lefttosolve.com.

As far as we can tell, this is the first report that Conjecture 1 is false, about three and a half years after it was posed, and the first determination of $`\mathrm{ex}_H(n, C_6)`$.
