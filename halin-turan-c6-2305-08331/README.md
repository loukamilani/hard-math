# The Halin Turán number of the 6-cycle: Conjecture 1 of arXiv:2305.08331 is false

Status: not peer reviewed, prepared with assistance from Claude (Anthropic). The counterexamples were found by one pass. A second pass verified them with its own program (`halin_check.py`), testing for 6-cycles in two independent ways, and re-ran the exhaustive search for small orders.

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

**Denser examples.** The first pass also found these:

- a root with $`m`$ children, each a vertex carrying the three branches $`S_4, X, S_4`$, giving $`e = \frac{18}{11}(n-1)`$;
- a $`C_6`$-free Halin graph with 73 vertices and 118 edges.

So the true constant is at least $`1.638\ldots`$. It remains open.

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

## Effect on the paper

The paper's proved results, its Theorem 3 on $`\mathrm{ex}_H(n, C_4)`$ among them, are not affected. Only Conjecture 1 fails.

## Prior work

We found no work that addresses this conjecture:

- OpenAlex and Semantic Scholar list no citing works.
- No later arXiv paper on Halin Turán numbers turned up, and a web search found nothing.
- GitHub issue, pull request and code searches for the arXiv number and "Halin Turán" found nothing relevant.
- The conjecture is not listed on lefttosolve.com.

As far as we can tell, this is the first report that Conjecture 1 is false, about three and a half years after it was posed.
