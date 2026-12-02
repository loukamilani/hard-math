# Checks and short proofs for a list of spectral graph conjectures

Tristan Cazenave's paper *Lemmas and Conjectures in Spectral Graph Theory* ends with a list of "the most interesting unrefuted conjectures", machine-generated and tested by the author on all connected graphs with at most 9 vertices. This note pushes the exhaustive test to all 1,006,700,565 connected graphs on 11 vertices, gives proofs of six items on the list, and derives three more from a theorem announced in 2026. [Paper](https://arxiv.org/abs/2611.03879)

Throughout, $G$ is a connected simple graph with $n\geq 2$ vertices and $m$ edges. $\lambda_1\geq\lambda_2\geq\dots$ are the adjacency eigenvalues, $\mu_1\geq\mu_2\geq\dots$ the Laplacian eigenvalues, $\mathrm{rk}$ the rank of the adjacency matrix, $\Delta$ the maximum degree, and $R=\sum_{uv\in E}(d_ud_v)^{-1/2}$ the Randić index.

## Where each item stands

| Item | Statement | Result here |
| --- | --- | --- |
| 1 | $R\geq\lambda_2+1$ | True, given the square-energy theorem. Derivation below |
| 1a, 1b | $2m\geq\lambda_1^2+(\lambda_2+1)^2$ and $m\geq\lambda_1(\lambda_2+1)$ | True, given the square-energy theorem. Derivation below |
| 2 | $\lambda_2\leq\mu_1-2$ | False. Exactly one counterexample with at most 11 vertices |
| 3 | $2R\leq\mathrm{rk}\cdot\lambda_1$ | **True.** Proof below |
| 4 | $\lambda_1\leq R+\mu_2$ | **True.** Proof below |
| 5 | $\mu_2+\mathrm{rk}\leq 2m$ | **True.** Proof below |
| 6(i) | $R^2\geq(m+1)/2$ | **True.** Proof below |
| 6(ii) | $\mu_2^2\geq4\lambda_2+1$ | **True.** Proof below |
| 6(iii) | $\mu_1^2\geq4\lambda_2+8$ | No counterexample with at most 16 vertices |
| 6(iv), first half | $R\geq\tfrac23\sqrt m+\tfrac13$ | **True.** Proof below |
| 6(iv), second half | $R\geq\tfrac32\sqrt{\mathrm{rk}}+1-\tfrac32\sqrt2$ | No counterexample with at most 10 vertices |
| 7 | $R\geq\mathrm{rad}+\sqrt2-\tfrac32$ | Not examined |

## Proofs

**Size bound.** $R\geq\tfrac14\bigl(1+\sqrt{8m+1}\bigr)$, with equality for complete graphs.

The paper's Theorem 2 (Favaron, Mahéo, Saclé) gives $m\leq\lambda_1R$ and its Theorem 3 (Hong) gives $\lambda_1^2\leq2m-n+1$. Put $s=\sqrt{8m+1}$. Since $m\leq n(n-1)/2$ we have $n\geq(1+s)/2$, so

$$\lambda_1^2\leq 2m-n+1\leq\frac{s^2-1}{4}-\frac{s-1}{2}=\frac{(s-1)^2}{4}.$$

Hence $\lambda_1\leq(s-1)/2$ and $R\geq m/\lambda_1\geq 2m/(s-1)=(s+1)/4$. This lower bound in terms of the number of edges is classical in the literature on the Randić index; the point here is only that it follows in three lines from two results the paper already proves.

**Item 6(i).** By the size bound, $R^2\geq(s+1)^2/16=(8m+2+2s)/16\geq(8m+8)/16$, because $s\geq3$.

**Item 6(iv), first half.** $(s+1)/4\geq(2\sqrt m+1)/3$ is equivalent to $3s\geq8\sqrt m+1$. Squaring, this is $72m+9\geq64m+16\sqrt m+1$, that is $8(\sqrt m-1)^2\geq0$.

**Items 1, 1a and 1b.** These follow from a result that is itself recent. Write $s^-$ for the sum of the squares of the negative adjacency eigenvalues. Liu, Tang and Zhang announced a proof that $s^-\geq n-1$ for every connected graph, a conjecture of Elphick, Farber, Goldberg and Wocjan. Their paper is a preprint, so the three items are proved here only relative to it. [Preprint](https://arxiv.org/abs/2607.18031)

Grant $s^-\geq n-1$. The squares of all eigenvalues sum to $2m$, so the squares of the positive eigenvalues sum to at most $2m-n+1$. We also use the classical bound $\lambda_2\leq n/2-1$ and the fact that $\lambda_2\geq-1$.

- If $\lambda_2\geq0$, then $\lambda_1^2+\lambda_2^2\leq2m-n+1$, so $\lambda_1^2+(\lambda_2+1)^2\leq2m-n+1+2\lambda_2+1\leq2m$.
- If $\lambda_2<0$, then $\lambda_1^2\leq2m-n+1$ and $(\lambda_2+1)^2\leq1\leq n-1$, so again $\lambda_1^2+(\lambda_2+1)^2\leq2m$.

This is item 1a. Since $\lambda_2+1\geq0$, the inequality $2\lambda_1(\lambda_2+1)\leq\lambda_1^2+(\lambda_2+1)^2$ gives item 1b, and then $R\geq m/\lambda_1\geq\lambda_2+1$ by the paper's Theorem 2, which is item 1. The paper itself notes that 1a implies 1b implies 1; the new step is that 1a follows from the square-energy bound. `item1_steps.py` checks the ingredients on every small graph.

**Item 3.** Let $N=D^{-1/2}AD^{-1/2}$ be the normalised adjacency matrix, where $D$ is the diagonal matrix of degrees. It has the same rank as the adjacency matrix, and its eigenvalues $\nu_i$ lie between $-1$ and $1$. Therefore

$$\mathrm{rk}\geq\sum_i\nu_i^2=\mathrm{tr}(N^2)=2\sum_{uv\in E}\frac{1}{d_ud_v}.$$

By the Cauchy–Schwarz inequality, $R^2\leq m\sum_{uv\in E}1/(d_ud_v)$, so $\mathrm{rk}\geq2R^2/m$. Finally $m\leq\lambda_1R$, the paper's Theorem 2, gives $2R^2/m\geq2R/\lambda_1$, which is the claim. Equality throughout forces every nonzero $\nu_i$ to be $1$ or $-1$. For a connected graph that means rank 2, so the graph is complete bipartite, and complete bipartite graphs do give equality. `item3_steps.py` checks the three inequalities of this chain separately on every small graph.

**Item 4.** For $n=2$ both sides equal 1. Let $n\geq3$, let $u$ be a vertex of maximum degree $\Delta$, and let $d_2$ be the second largest degree. The adjacency matrix is the sum of the adjacency matrix of the star at $u$, whose largest eigenvalue is $\sqrt\Delta$, and that of $G-u$. By Weyl's inequality,

$$\lambda_1(G)\leq\sqrt\Delta+\lambda_1(G-u).$$

Every vertex of $G-u$ has degree at most $d_2$, so $\lambda_1(G-u)\leq d_2$, and $d_2\leq\mu_2$ by the theorem of Li and Pan on the second largest Laplacian eigenvalue. Finally $\sqrt\Delta\leq\sqrt{n-1}\leq R$ by the Bollobás–Erdős bound. Together, $\lambda_1\leq R+\mu_2$. `item4_steps.py` checks the five inequalities separately on every small graph. This item has also been reported settled in a public issue tracker (`the-omega-institute/trureturing`), which we have not inspected.

**Item 5.** If $m\geq n$, then $\mu_2\leq\mu_1\leq n$ and $\mathrm{rk}\leq n$, so $\mu_2+\mathrm{rk}\leq2n\leq2m$.

Otherwise $G$ is a tree $T$. The rank of a tree is twice its matching number, so $\mathrm{rk}\leq2\lfloor n/2\rfloor$. We claim $\mu_2\leq\lfloor n/2\rfloor+1$ for $n\geq3$. Let $v$ be a centroid of $T$, so every component of $T-v$ has at most $\lfloor n/2\rfloor$ vertices. Delete the row and column of $v$ from the Laplacian of $T$. By Cauchy interlacing, $\mu_2$ is at most the largest eigenvalue of what remains. That matrix is block diagonal with one block per component $C$ of $T-v$, and the block of $C$ is the Laplacian of $C$ with $1$ added on the diagonal at the neighbour $u$ of $v$. This block is in turn the Laplacian of the tree $C^+$, obtained from $C$ by hanging a new leaf on $u$, with the row and column of the new leaf deleted. Its largest eigenvalue is therefore at most $\mu_1(C^+)$, which is at most the number of vertices of $C^+$, that is at most $\lfloor n/2\rfloor+1$.

So $\mu_2+\mathrm{rk}\leq3\lfloor n/2\rfloor+1$, and this is at most $2n-2=2m$ for every odd $n\geq3$ and every even $n\geq6$. The remaining trees are $K_2$ ($0+2=2$), the path on four vertices ($2+4=6$) and the star on four vertices ($1+2\leq6$). A formal proof of this item has also been reported in a public issue tracker (`the-omega-institute/trureturing`, issue 26564), which we have not inspected.

**Item 6(ii).** Two standard facts are used: adding edges or vertices to a graph cannot decrease any Laplacian eigenvalue, and deleting a vertex interlaces eigenvalues (for the adjacency matrix $\lambda_2(G)\leq\lambda_1(G-v)$; for the Laplacian, $\mu_2(G)$ is at least the second largest eigenvalue of the Laplacian with the row and column of $v$ deleted). `item6ii_cases.py` runs the finite checks quoted below.

For $n=2$ the claim reads $0\geq-3$. Let $n\geq3$, so $\mu_2\geq1$ because $G$ contains a path on three vertices.

1. If $\lambda_2\leq0$, then $\mu_2^2\geq1\geq4\lambda_2+1$.
2. If $\lambda_2\geq2$, the paper's Theorem 1, $\mu_2\geq\lambda_2+1$, gives $\mu_2^2\geq\lambda_2^2+2\lambda_2+1\geq4\lambda_2+1$.
3. Otherwise $0<\lambda_2<2$, so $4\lambda_2+1<9$ and it is enough to show $\mu_2\geq3$ wherever possible.

   - *Two vertices of degree at least 3.* Pick three edges at each, including the edge between them for both if they are adjacent. Their union is one of seven small graphs, according to whether the two vertices are adjacent and how many neighbours they share, and each has $\mu_2\geq3$. So $\mu_2(G)\geq3$.
   - *No vertex of degree at least 3.* Then $G$ is a path or a cycle. For a path, $\mu_2=2+2\cos(2\pi/n)$, which is at least 3 for $n\geq6$, and $n=3,4,5$ are checked directly. For a cycle, $\mu_2\geq2+2c$ and $\lambda_2=2c$ with $c=\cos(2\pi/n)$, and $(2+2c)^2-8c-1=4c^2+3>0$.
   - *Exactly one vertex of degree at least 3.* Call it $h$. Then $G-h$ is a disjoint union of paths, each joined to $h$ at one end (a leg) or at both ends (a petal). Let $L$ be the largest number of vertices in one of these paths. If $L=1$ the graph is a star and $\lambda_2=0$. If $L\geq6$, delete the row and column of $h$ from the Laplacian: the block of the longest path has second largest eigenvalue $2+2\cos\frac{4\pi}{2L+1}$ for a leg and $2+2\cos\frac{2\pi}{L+1}$ for a petal, both above 3, so $\mu_2\geq3$. If $2\leq L\leq5$, then $\lambda_2\leq\lambda_1(G-h)=2\cos\frac{\pi}{L+1}$, and $G$ contains either the spider with legs of lengths $L,1,1$ or the cycle on $L+1$ vertices with one pendant vertex. For $L=2,3,4,5$ these eight graphs have $\mu_2$ equal to $2.311,\ 3,\ 3.360,\ 3.564$ (spiders) and $3,\ 2.689,\ 3.618,\ 3.414$ (cycles with a pendant vertex), each at least the required $\sqrt{8\cos\frac{\pi}{L+1}+1}=2.236,\ 2.580,\ 2.734,\ 2.816$.

Equality holds for stars.

**A reduction for item 6(iii).** This is not a proof, but it says where a counterexample would have to be. The item holds whenever $\Delta\geq4$, because $\mu_1\geq\Delta+1$ and $\lambda_2\leq\Delta$, and $(\Delta+1)^2\geq4\Delta+8$ once $\Delta\geq4$. Paths and cycles satisfy it too, so a counterexample would have maximum degree exactly 3. It would also need $\lambda_2>2$, since $\mu_1\geq4$ when $\Delta=3$. `subcubic.py` runs over every connected graph with maximum degree at most 3 and up to 16 vertices (4,101,318 graphs of order 16) and finds none: among those with $\lambda_2>2$ the smallest value of $\mu_1^2-4\lambda_2-8$ decreases with the order towards 1 (it is $+1.03$ at 16 vertices). Together with the reduction, the item holds for every connected graph with at most 16 vertices.

## Exhaustive data

`exhaustive_check.py` runs over every connected graph of a given order and reports, for each item, the smallest value of right side minus left side. A negative entry is a violation. The table lists those minima.

| Vertices | Graphs | 1 | 1a | 1b | 2 | 3 | 4 | 6(ii) | 6(iii) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 112 | +0.2343 | +0.7075 | +0.4042 | +0.4851 | 0 | +1.0000 | 0 | +0.9403 |
| 7 | 853 | +0.4142 | +1.2351 | +0.6253 | +0.3877 | 0 | +1.0000 | 0 | +0.7979 |
| 8 | 11,117 | +0.1908 | +0.7178 | +0.4782 | +0.2280 | 0 | +1.0000 | 0 | +0.6769 |
| 9 | 261,080 | +0.4142 | +1.3487 | +0.6776 | +0.1327 | 0 | +1.0000 | 0 | +0.5775 |
| 10 | 11,716,571 | +0.1604 | +0.7420 | +0.5465 | +0.0374 | 0 | +1.0000 | 0 | +0.4965 |
| 11 | 1,006,700,565 | +0.4142 | +1.4363 | +0.7197 | −0.0232 | 0 | +1.0000 | 0 | +0.4302 |

The zeros are equality cases: complete bipartite graphs for item 3 and stars for item 6(ii). The minimum for item 4 is exactly 1, also at stars. For item 1 the minimum on even orders is attained by two equal cliques joined by an edge and tends to 0 as the cliques grow.

**The counterexample to item 2.** Among all connected graphs with at most 11 vertices, exactly one violates $\lambda_2\leq\mu_1-2$: graph6 string ``J?`CQGoiAg?``, which is two copies of $K_4$ minus an edge joined by a path with three inner vertices. It has $\lambda_2\approx2.6412$ and $\mu_1\approx4.6180$. This graph had already been reported publicly as a counterexample (the repository `Sulayman22S/gap-is-one`, which we have not inspected). What the exhaustive run adds is that it is the smallest counterexample and the only one of its order. Lengthening the path keeps the violation: for 3 to 40 inner vertices the gap $\mu_1-2-\lambda_2$ stays negative and decreases towards about $-0.077$.

**Item 6(iv), second half.** `rank_vs_randic.py` records the smallest Randić index for each rank over all connected graphs with at most 10 vertices.

| Rank | Smallest $R$ | Bound $\tfrac32\sqrt{\mathrm{rk}}+1-\tfrac32\sqrt2$ | Margin |
| ---: | ---: | ---: | ---: |
| 2 | 1.0000 | 1.0000 | 0 |
| 3 | 1.5000 | 1.4768 | +0.0232 |
| 4 | 1.8938 | 1.8787 | +0.0152 |
| 5 | 2.3660 | 2.2328 | +0.1332 |
| 6 | 2.7121 | 2.5529 | +0.1592 |
| 7 | 3.1861 | 2.8473 | +0.3388 |
| 8 | 3.4815 | 3.1213 | +0.3602 |
| 9 | 3.9659 | 3.3787 | +0.5872 |
| 10 | 4.2190 | 3.6221 | +0.5969 |

The tightest cases are the triangle (rank 3) and the triangle with a pendant vertex (rank 4). The smallest Randić index grows roughly linearly with the rank while the bound grows like its square root, so the margin widens.

## Reproduce

The scripts need Python 3 with numpy, and `nauty-geng` from the nauty package. `tree_check.py` also needs networkx and `nauty-gentreeg`.

```sh
python3 exhaustive_check.py 10 64     # all 11,716,571 connected graphs on 10 vertices, split into 64 parts
python3 exhaustive_check.py 11 2048   # all graphs on 11 vertices; about an hour on four cores
python3 rank_vs_randic.py 10 2        # smallest Randic index per rank, up to 10 vertices, 2 processes
python3 tree_check.py 17              # mu_2 <= ceil(n/2) and item 5 on every tree up to 17 vertices
python3 item1_steps.py 9              # the ingredients behind items 1, 1a, 1b, up to 9 vertices
python3 item3_steps.py 9              # the three steps of the proof of item 3, up to 9 vertices
python3 item4_steps.py 9              # the five inequalities in the proof of item 4, up to 9 vertices
python3 item6ii_cases.py              # the finite checks in the proof of item 6(ii); needs networkx
python3 subcubic.py 16 4              # item 6(iii) on all graphs of maximum degree 3 up to 16 vertices, 4 processes
```

`results_n6_to_10.txt` and `results_n11.txt` are the raw outputs behind the first table. Eigenvalues are computed in double precision; a violation is counted when a margin is below $-10^{-9}$, and an eigenvalue is treated as zero for the rank when its absolute value is below $10^{-7}$. The one violation found has margin $-0.0232$, far from that threshold.

## Status

Nothing here has been peer reviewed. The proofs are short enough to check by hand. No claim is made that they are new: items like these may already have been settled in places we did not find. The note and scripts were prepared with assistance from Claude.
