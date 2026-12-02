# Degrees not divisible by 3: every degree from 41 on

The parent folder shows that $`i(G)\le\gamma_e(G)`$ (TxGraffiti Conjecture 3) fails for regular graphs of every degree divisible by 3. This folder extends the failure to **every degree $`r\ge41`$**, including those not divisible by 3. Degrees $`4,5,7,8,\dots,37,38,40`$ remain open.

Notation: $`i`$ is the independent domination number (the size of a smallest maximal independent set) and $`\gamma_e`$ is the edge domination number (the size of a smallest maximal matching), written $`\mu^{\ast}`$ in the parent folder.

## The base graph

`base_H1.json` describes a cubic graph $`H_1`$ on 60 vertices. It is the formula graph of an unsatisfiable 3-CNF formula with 18 variables and 24 clauses, in which every literal occurs exactly twice:

- each variable $`x_j`$ gives two adjacent vertices, one for $`x_j`$ and one for its negation;
- each clause gives a vertex adjacent to its three literals.

Its matching of the 18 variable edges is maximal, because the clause vertices are pairwise non-adjacent, so $`\gamma_e(H_1)\le18`$; and $`i(H_1)=19`$. The file also gives an integer vector $`\varepsilon`$ with entries in $`\lbrace-1,0,1,2\rbrace`$ such that $`A\varepsilon=\mathbf 1`$, where $`A`$ is the adjacency matrix of $`H_1`$.

## The construction

For an integer $`t\ge14`$ and $`s=\pm1`$, let $`G_{t,s}`$ be the weighted blow-up of $`H_1`$ with weights $`w=t\mathbf 1+s\varepsilon`$: each vertex $`u`$ of $`H_1`$ is replaced by $`w(u)\ge t-2\ge1`$ pairwise non-adjacent copies, and the copies of $`u`$ and $`v`$ are completely joined whenever $`uv`$ is an edge of $`H_1`$.

**Theorem.** $`G_{t,s}`$ is a connected $`(3t+s)`$-regular graph with

```math
i(G_{t,s})-\gamma_e(G_{t,s})\ \ge\ t-13 .
```

The degrees $`3t\pm1`$ with $`t\ge14`$ are exactly the integers $`r\ge41`$ not divisible by 3. Together with the parent folder, $`i\le\gamma_e`$ fails in every degree $`r\ge41`$.

## Proof

**Regularity and connectivity.** A copy of $`u`$ is adjacent to $`\sum_{v\sim u}w(v)=3t+s(A\varepsilon)_u=3t+s`$ vertices. $`H_1`$ is connected and every class is non-empty, so $`G_{t,s}`$ is connected.

**Independent domination.** Copies of the same vertex are non-adjacent and have the same neighbours, so a maximal independent set of $`G_{t,s}`$ that contains one copy of $`u`$ contains all of them. Hence the maximal independent sets of $`G_{t,s}`$ are exactly the unions of whole classes over the maximal independent sets $`P`$ of $`H_1`$, and

```math
i(G_{t,s})=\min_P\big(t\lvert P\rvert+s\,\varepsilon(P)\big)\ \ge\ \min_P\big(14\lvert P\rvert+s\,\varepsilon(P)\big)+(t-14)\min_P\lvert P\rvert = i(G_{14,s})+19(t-14).
```

The two values at $`t=14`$ are $`i(G_{14,-1})=253`$ and $`i(G_{14,+1})=265`$ (minimum weight of a maximal independent set of $`H_1`$, computed exactly).

**Edge domination.** At $`t=14`$ there is a maximal matching of $`G_{14,s}`$ of size 252 (for $`s=-1`$) or 264 (for $`s=+1`$) in which every unmatched vertex lies in a clause class. For larger $`t`$, add $`t-14`$ more matched pairs between the two classes of each of the 18 variable edges, and leave the $`t-14`$ new copies of each clause vertex unmatched. The unmatched vertices still lie only in clause classes, which are pairwise non-adjacent, so the matching is maximal. Its size is $`252+18(t-14)`$ or $`264+18(t-14)`$.

**Conclusion.** $`i-\gamma_e\ge1+19(t-14)-18(t-14)=t-13`$. $`\square`$

## The two smallest examples

| Graph | Degree | Vertices | Edges | $`i`$ | $`\gamma_e`$ at most |
| --- | ---: | ---: | ---: | ---: | ---: |
| `G41.edgelist` ($`t=14`$, $`s=-1`$) | 41 | 820 | 16,810 | 253 | 252 |
| `G43.edgelist` ($`t=14`$, $`s=+1`$) | 43 | 860 | 18,490 | 265 | 264 |

Each edge list starts with a line giving the numbers of vertices and edges. `G41_maximal_matching.txt` and `G43_maximal_matching.txt` give explicit maximal matchings of sizes 252 and 264.

## Verification

- `verify.py` rebuilds $`H_1`$ and $`\varepsilon`$ from `base_H1.json` and checks that $`H_1`$ is cubic and connected and that $`A\varepsilon=\mathbf1`$. For each $`t`$ up to a bound given on the command line (default 14) and both signs, it computes $`i(G_{t,s})`$ exactly as the minimum weight of a maximal independent set of $`H_1`$, and an upper bound for $`\gamma_e`$ from the optimal matching pattern on $`H_1`$; both are optimal solutions of CP-SAT models. For $`t=14`$ it also builds the explicit graphs and checks that the matching it constructs is a maximal matching of them. `results.txt` is the output of a run with bound 17, which finished $`t=14,15,16`$ for both signs and $`t=17`$ for $`s=-1`$ before reaching its time limit; in every case the gap is exactly $`t-13`$, as the theorem predicts. Larger $`t`$ is covered by the proof.
- `check_lift.py` confirms that at $`t=14`$ a matching pattern of the stated size exists with all unmatched copies in clause classes, which is the hypothesis of the extension step. Output: `results_lift.txt`.
- The explicit edge lists were also checked directly: both graphs are regular of the stated degree and connected, and the given matchings are maximal.

Separately, during the search the value $`i(G_{14,\pm1})`$ was confirmed three more ways: full enumeration of the 13,592,502 maximal independent sets of $`H_1`$, the MILP solver HiGHS, and a CP-SAT proof directly on the explicit 820- and 860-vertex graphs that no independent dominating set of size 252 (respectively 264) exists.

## How it was found, and why the degree does not go lower here

The base was found by composing small unsatisfiable formula gadgets and searching for a formula graph that admits an integer vector $`\varepsilon`$ with $`A\varepsilon=\mathbf1`$; such a vector is what makes a weighted blow-up regular of degree not divisible by 3. For these formula graphs one can show that literal pairs cannot carry equal weights, which costs a fixed amount in the comparison of $`i`$ with $`\gamma_e`$ and explains why the first gap appears only at $`t=14`$. At $`t=13`$ (degrees 38 and 40) the best bases tie exactly.

## Prior work

The cubic counterexample with 50 vertices is from Afrasyab ([arXiv:2609.10783](https://arxiv.org/abs/2609.10783)) and Butz ([repository](https://github.com/andrewbutz22-cosmic/cubic-domination-counterexamples)); the extension to multiples of 3 by uniform blow-up is in the parent folder and is credited there to Butz. The weaker inequality $`\gamma\le\gamma_e`$ is a theorem for degree at least 7 (Gupta, [arXiv:2608.22498](https://arxiv.org/abs/2608.22498)). We found no earlier counterexample to $`i\le\gamma_e`$ in a degree not divisible by 3: the search covered those papers, the formal-conjectures issue tracker, Butz's repository, and a public log from 24 November 2026 that reports none.

## Status

Not peer reviewed. Prepared with assistance from Claude.
