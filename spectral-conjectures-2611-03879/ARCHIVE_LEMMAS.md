# Five more lemmas from the paper's archive

The archive that accompanies Cazenave's paper contains a lemma library. Eleven of its lemmas are marked as found by mining and unproved. One is the Caporossi–Hansen form of item 7. Five are parts of item 6 and are proved in the [main note](README.md). This page proves the remaining five. With them, every mined lemma of the library except the Caporossi–Hansen one is a theorem, and 176 of the 3,798 statements that the archive lists as proved only conditionally become unconditional (a count over the archive's index of the statements that depend on these lemmas alone). [Archive](https://www.lamsade.dauphine.fr/~cazenave/papers/preuves_spectrales.zip)

Notation is as in the main note; in addition $q_1$ is the largest eigenvalue of the signless Laplacian $D+A$. $G$ is connected with $n\geq2$ vertices.

| Archive name | Statement | Follows from |
| --- | --- | --- |
| mined_16 | $\sqrt{\mu_1}\leq\lambda_1+\sqrt2-1$ | Lemma A |
| mined_8 | $\sqrt{\mu_1}\leq\tfrac14\lambda_1^2+\tfrac54$ | Lemma A |
| mined_6 | $R^2\leq\tfrac13m^2+\tfrac23$ | $R\leq n/2$ and a check of 10 graphs |
| mined_19 | $\lambda_2\leq\tfrac13(m-1)$ | the trace bound and a check of 3,390 graphs |
| mined_20 | $\sqrt{\mu_2}\leq2\lambda_1-(\sqrt5+1-\sqrt2)$ | Lemma A, a structure lemma and 58 exact checks |

## Lemma A

**For every connected graph, $\mu_1\leq q_1\leq\lambda_1^2+1$. The second inequality is an equality exactly for stars.**

The first inequality is standard: for any vector $x$, $x^{\mathsf T}(D-A)x=\sum_{uv\in E}(x_u-x_v)^2\leq\sum_{uv\in E}(\lvert x_u\rvert+\lvert x_v\rvert)^2$, which is the quadratic form of $D+A$ at $\lvert x\rvert$.

For the second, let $B$ be the vertex–edge incidence matrix. Then $BB^{\mathsf T}=D+A$ and $B^{\mathsf T}B=2I+A_L$, where $A_L$ is the adjacency matrix of the line graph, so $q_1=2+\lambda_1(A_L)$. It is therefore enough to show $\lambda_1(A_L)\leq\lambda_1^2-1$. For a single edge this reads $0\leq0$. Otherwise let $y$ be the positive eigenvector of $A$ for $\lambda_1$ and give each edge $e=uv$ the weight $z_e=y_uy_v$. The edges adjacent to $e$ are the other edges at $u$ and the other edges at $v$, so

$$(A_Lz)_e=y_u(\lambda_1y_u-y_v)+y_v(\lambda_1y_v-y_u),\qquad(\lambda_1^2-1)z_e-(A_Lz)_e=(\lambda_1y_u-y_v)(\lambda_1y_v-y_u).$$

Both factors are nonnegative, because $\lambda_1y_u$ is the sum of $y$ over the neighbours of $u$, one of which is $v$, and likewise for $v$. So $A_Lz\leq(\lambda_1^2-1)z$ entrywise with $z$ positive, which gives $\lambda_1(A_L)\leq\lambda_1^2-1$.

If equality holds and there are at least two edges, the line graph is connected, so $A_Lz=(\lambda_1^2-1)z$ and for every edge one factor vanishes. A factor $\lambda_1y_u-y_v$ vanishes only when $v$ is the only neighbour of $u$. So every edge has an endpoint of degree 1, and a connected graph with that property is a star. Stars do give equality: $q_1=m+1$ and $\lambda_1^2=m$.

We found no source for this inequality in a short search. Known neighbours are $q_1\geq2\lambda_1$, $q_1=2+\lambda_1(A_L)$ and bounds for $q_1$ in terms of degrees.

**mined_16.** Put $c=\sqrt2-1$, so $c^2=1-2c$. Then $(\lambda_1+c)^2=\lambda_1^2+1+2c(\lambda_1-1)\geq\lambda_1^2+1\geq\mu_1$, because $\lambda_1\geq1$. Equality only for $K_2$.

**mined_8.** With $t=\lambda_1^2$, $\tfrac1{16}(t+5)^2-(t+1)=\tfrac1{16}(t-3)^2\geq0$, so $\mu_1\leq t+1\leq\tfrac1{16}(t+5)^2$. Equality only for the star with three leaves.

## mined_6 and mined_19

**mined_6.** By the inequality of arithmetic and geometric means $(d_ud_v)^{-1/2}\leq\tfrac12(1/d_u+1/d_v)$, and summing over the edges gives $R\leq n/2\leq(m+1)/2$. Now $\tfrac14(m+1)^2\leq\tfrac13(m^2+2)$ is equivalent to $(m-1)(m-5)\geq0$, which settles $m=1$ and $m\geq5$. The ten connected graphs with at most four edges are checked directly; equality holds for $K_2$ and the path on three vertices.

**mined_19.** If $\lambda_2\leq0$ there is nothing to prove. Otherwise $\lambda_2^2\leq\tfrac12(\lambda_1^2+\lambda_2^2)\leq m$, and $\sqrt m\leq\tfrac13(m-1)$ for $m\geq11$. The 3,390 connected graphs with at most ten edges are checked directly; equality holds for the path on five vertices.

## mined_20

**For every connected graph, $\sqrt{\mu_2}\leq2\lambda_1-c$ with $c=\sqrt5+1-\sqrt2\approx1.8219$. Equality holds only for the path on four vertices.**

Let $x_0=\tfrac13\bigl(2c+\sqrt{c^2+3}\bigr)\approx2.0525$, the larger root of $3x^2-4cx+c^2-1$.

*Large spectral radius.* If $\lambda_1\geq x_0$, Lemma A gives $\mu_2\leq\mu_1\leq\lambda_1^2+1$, and $(2x-c)^2-(x^2+1)=3x^2-4cx+c^2-1\geq0$ for $x\geq x_0$.

*Three facts for the rest.*

1. Deleting an edge $e$ changes the Laplacian by a positive semidefinite matrix of rank one, so by Weyl's inequality $\mu_2(G)\leq\mu_1(G-e)$, where $\mu_1$ of a disconnected graph is the largest value over its components.
2. A path has $\mu_1<4$. A tree with maximum degree 3 and exactly one vertex $o$ of degree 3 has $\mu_1<\tfrac92$: with weights $z_v=2^{-\mathrm{dist}(o,v)}$ one checks $(D+A)z\leq\tfrac92z$, with equality at $o$ and at vertices of degree 2 and strict inequality at leaves.
3. Consequently $\mu_2<4$ for paths and for trees with one vertex of degree 3 (delete an edge at that vertex; the pieces are paths), and $\mu_2<\tfrac92$ for trees with exactly two vertices of degree 3 and no vertex of larger degree (delete an edge on the path between them; each piece has at most one vertex of degree 3). For cycles $\mu_2\leq4$.

*Structure.* If $\lambda_1<x_0$, then $G$ is a cycle, the star with four leaves, or a tree with maximum degree at most 3 and at most two vertices of degree 3. Indeed:

- $\Delta\geq5$ gives $\lambda_1\geq\sqrt5>x_0$.
- If $\Delta=4$ and $G$ is not the star with four leaves, $G$ contains that star plus an edge between two leaves, or that star with one leaf extended by a further vertex. Both have $\lambda_1>x_0$.
- If $\Delta\leq3$ and $G$ has a cycle but is not a cycle, $G$ contains a cycle with one pendant edge. For cycle lengths 3 to 14 that graph has $\lambda_1>x_0$. For longer cycles it contains the tree $T(1,7,7)$, a vertex with three legs of lengths 1, 7 and 7, which has $\lambda_1\approx2.05288>x_0$.
- If $G$ is a tree with $\Delta\leq3$ and at least three vertices of degree 3, choose three of them on a common path, $u$, $v$, $w$ in this order (if no one of three lies between the other two, the branching point of the paths joining them is a fourth vertex of degree 3 and can serve as the middle one). Let $p\leq q$ be the distances from $v$ to $u$ and to $w$. If $p\geq6$, $G$ contains $T(1,7,7)$ centred at $v$. If $p\leq5$, $G$ contains the tree $Y(p,L_p)$ made of $u$ with two leaves, the path from $u$ to $v$, one leaf at $v$, and $L_p$ further vertices of the path beyond $v$, where $L_p=2,3,3,4,4$ for $p=1,\dots,5$. Each of these five trees has $\lambda_1>x_0$.

The 20 lower bounds for $\lambda_1$ used here are certified in exact rational arithmetic by `archive_lemma_checks.py`, through the bound $\lambda_1\geq\min_i(Ay)_i/y_i$ for a positive rational vector $y$. The smallest certified value is $2.05288$, at $T(1,7,7)$.

*Small spectral radius.* Let $\lambda_1<x_0$.

- Cycles, the star with four leaves, and trees with exactly two vertices of degree 3 have $\lambda_1\geq2$ (such a tree contains a path with two leaves added at each end, on which the vector equal to 1 on the four leaves and 2 elsewhere is an eigenvector for 2). By fact 3, or directly for the star, $\mu_2<\tfrac92<(4-c)^2\leq(2\lambda_1-c)^2$.
- For paths and trees with one vertex of degree 3, fact 3 gives $\sqrt{\mu_2}<2$, which is at most $2\lambda_1-c$ as soon as $\lambda_1\geq1+c/2\approx1.911$. If $\lambda_1<1.911$, the graph contains no path on ten vertices, since that path has $\lambda_1=2\cos(\pi/11)\approx1.919$. That leaves the paths on 2 to 9 vertices and the trees with three legs whose two longest legs have total length at most 8: 38 graphs. The script checks them at 40 digits. The path on four vertices gives equality, since there $\lambda_1=\tfrac12(1+\sqrt5)$ and $\mu_2=2$; all others have slack at least $0.0065$.

## Reproduce

```sh
python3 archive_lemma_checks.py     # all finite checks on this page; needs nauty-geng, networkx, mpmath
```

`results_archive_lemma_checks.txt` is its output.

## Status

Not peer reviewed. Lemma A and the two short proofs were read through independently; the proof of mined_20 was found by a second line of work and its finite checks were then reproduced with the separate program in this folder. The count of 176 depends on the archive's own record of which lemmas each conditional proof uses. Prepared with assistance from Claude.
