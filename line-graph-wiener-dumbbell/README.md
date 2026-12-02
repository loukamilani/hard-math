# Wiener index of line graphs: the dumbbell conjecture needs $`n \ge 163`$

Status: not peer reviewed, prepared with assistance from Claude (Anthropic). Found by one pass and verified by a second pass with its own programs. This is a small correction, not a deep result: as stated, the conjecture fails for every $`n`$ from 4 to 162, and the complete graph is the counterexample. The corrected statement, for $`n \ge 163`$, remains open.

## The conjecture

For a graph $`G`$, $`W(L(G))`$ is the Wiener index (the sum of all pairwise distances) of its line graph. Gutman asked which $`n`$-vertex graph maximises $`W(L(G))`$. Knor, Škrekovski and Tepeh conjectured:

> **Conjecture 7.9** (*Mathematical aspects of Wiener index*, [arXiv:1510.00800](https://arxiv.org/abs/1510.00800), Ars Math. Contemp. 11 (2016)). In the class of graphs $`G`$ on $`n`$ vertices, $`W(L(G))`$ attains maximum for some dumbell graph.

Their 2023 survey *Selected topics on Wiener index* ([arXiv:2303.11405](https://arxiv.org/abs/2303.11405)) restates it as open Conjecture 69. There, a dumbbell graph $`D_c(a,b)`$ is a path $`v_1\cdots v_c`$ with $`v_1`$ joined to a vertex of $`K_a`$ and $`v_c`$ joined to a vertex of $`K_b`$, of order $`a+b+c`$. Neither statement restricts $`n`$. By contrast, the companion bipartite conjecture (7.10, survey Conjecture 70) is stated for large $`n`$.

## The complete graph beats every dumbbell up to $`n = 162`$

Every dumbbell has a bridge, so $`K_n`$ ($`n \ge 3`$) is never a dumbbell. In $`L(K_n)`$ two edges are at distance 1 if they share a vertex and 2 otherwise, so

```math
W(L(K_n)) = 2\binom{\binom n2}{2} - n\binom{n-1}{2}.
```

Comparing with the best dumbbell for every $`n`$:

| $`n`$ | $`W(L(K_n))`$ | best dumbbell | its $`(a,b,c)`$ |
|---|---|---|---|
| 4 | 18 | 4 | $`(2,1,1)`$, i.e. $`P_4`$ |
| 10 | 1,620 | 715 | $`(8,1,1)`$ |
| 100 | 24,012,450 | 22,153,540 | $`(98,1,1)`$ |
| 162 | 167,968,080 | 167,678,050 | $`(67,67,28)`$ |
| 163 | 172,180,323 | **172,736,923** | $`(68,67,28)`$ |

So for every $`4 \le n \le 162`$, $`K_n`$ has a strictly larger $`W(L(\cdot))\,`$ than every dumbbell on $`n`$ vertices, and the conjecture as stated is false. From $`n = 163`$ on, the balanced dumbbells $`D_{28}(68,67)`$, and so on, overtake $`K_n`$.

For $`4 \le n \le 8`$, $`K_n`$ is the unique maximiser over all connected graphs on $`n`$ vertices (`exhaust_output.txt`). The first pass extended this to $`n = 9`$.

The corrected statement, that for $`n \ge 163`$ the maximum is attained by a dumbbell, remains open. It is consistent with the asymptotic result of Dankelmann, Gutman, Mukwembi and Swart that the conjecture cites. The first pass found that at $`n = 170`$ generalised dumbbells, where the path end is joined to 2–5 clique vertices, do not beat plain dumbbells.

## Verification (`wiener_check.py`)

- $`W(L(D_c(a,b)))`$ is computed exactly from edge classes along the dumbbell, using $`d_{L(G)}(e,f) = 1 + \min_{x\in e,\,y\in f} d_G(x,y)`$. This formula agrees with breadth-first search on the actual line graphs for all 816 dumbbells with $`n \le 18`$.
- The closed form for $`K_n`$ agrees with breadth-first search for $`n \le 12`$.
- The maximum over all $`(a,b,c)`$ is then taken for every $`n \le 170`$. The first $`n`$ at which a dumbbell reaches $`W(L(K_n))`$ is 163.
- The first pass obtained the same values with two further implementations, including a closed-form polynomial in $`a, b, c`$, for all $`n \le 399`$.

## Prior work

The 2023 survey still lists the conjecture as open. Web and arXiv searches found no earlier report that it fails for small $`n`$. The oversight is presumably that the authors intended "for $`n`$ large", as in their bipartite companion conjecture. What this note adds is the exact threshold, 163.
