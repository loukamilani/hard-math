# Checks and short proofs for a list of spectral graph conjectures

Tristan Cazenave's paper *Lemmas and Conjectures in Spectral Graph Theory* ends with a list of "the most interesting unrefuted conjectures", machine-generated and tested by the author on all connected graphs with at most 9 vertices. This note pushes the exhaustive test of items 1 to 5, 6(ii) and 6(iii) to all 1,006,700,565 connected graphs on 11 vertices, gives short self-contained proofs of six items on the list and computer-assisted proofs of two more, and derives three more from a theorem announced in 2026. With these, every part of items 1 to 6 is settled; item 7, a well-known open conjecture, is not touched. Several items were also taken up by others within days of the paper; the section on prior work says which. A [second page](ARCHIVE_LEMMAS.md) proves five further lemmas that the paper's archive lists as unproved, a [third page](ARCHIVE_REFUTATIONS.md) refutes eleven statements that the archive lists as open, and the folder [archive-solver](archive-solver/) lists 324 of the archive's conditional statements and 801 of its open statements that an SMT solver now proves unconditionally, plus 1,545 further open statements proved conditionally on arXiv:2607.18031. [Paper](https://arxiv.org/abs/2611.03879)

Throughout, $G$ is a connected simple graph with $n\geq 2$ vertices and $m$ edges. $\lambda_1\geq\lambda_2\geq\dots$ are the adjacency eigenvalues, $\mu_1\geq\mu_2\geq\dots$ the Laplacian eigenvalues, $\mathrm{rk}$ the rank of the adjacency matrix, $\Delta$ the maximum degree, and $R=\sum_{uv\in E}(d_ud_v)^{-1/2}$ the Randić index.

## Where each item stands

| Item | Statement | Result here |
| --- | --- | --- |
| 1 | $R\geq\lambda_2+1$ | True, given the square-energy theorem. Derivation below |
| 1a, 1b | $2m\geq\lambda_1^2+(\lambda_2+1)^2$ and $m\geq\lambda_1(\lambda_2+1)$ | True, given the square-energy theorem. Derivation below |
| 2 | $\lambda_2\leq\mu_1-2$ | False (known). Exactly one counterexample with at most 11 vertices |
| 3 | $2R\leq\mathrm{rk}\cdot\lambda_1$ | **True.** Proof below. Also follows from a published theorem |
| 4 | $\lambda_1\leq R+\mu_2$ | **True.** Proof below. Proved earlier by others |
| 5 | $\mu_2+\mathrm{rk}\leq 2m$ | **True.** Proof below. An outline was posted earlier by others |
| 6(i) | $R^2\geq(m+1)/2$ | **True.** Proof below |
| 6(ii) | $\mu_2^2\geq4\lambda_2+1$ | **True.** Proof below |
| 6(iii) | $\mu_1^2\geq4\lambda_2+8$ | **True.** Computer-assisted proof below |
| 6(iv), first half | $R\geq\tfrac23\sqrt m+\tfrac13$ | **True.** Proof below |
| 6(iv), second half | $R\geq\tfrac32\sqrt{\mathrm{rk}}+1-\tfrac32\sqrt2$ | **True.** Computer-assisted proof below |
| 7 | $R\geq\mathrm{rad}+\sqrt2-\tfrac32$ | Not examined. This is the Caporossi–Hansen conjecture |

## Proofs

**Size bound.** $R\geq\tfrac14\bigl(1+\sqrt{8m+1}\bigr)$, with equality for complete graphs.

The paper's Theorem 2 (Favaron, Mahéo, Saclé) gives $m\leq\lambda_1R$ and its Theorem 3 (Hong) gives $\lambda_1^2\leq2m-n+1$. Put $s=\sqrt{8m+1}$. Since $m\leq n(n-1)/2$ we have $n\geq(1+s)/2$, so

$$\lambda_1^2\leq 2m-n+1\leq\frac{s^2-1}{4}-\frac{s-1}{2}=\frac{(s-1)^2}{4}.$$

Hence $\lambda_1\leq(s-1)/2$ and $R\geq m/\lambda_1\geq 2m/(s-1)=(s+1)/4$. So the bound follows in three lines from two results the paper already proves.

**Item 6(i).** By the size bound, $R^2\geq(s+1)^2/16=(8m+2+2s)/16\geq(8m+8)/16$, because $s\geq3$.

**Item 6(iv), first half.** $(s+1)/4\geq(2\sqrt m+1)/3$ is equivalent to $3s\geq8\sqrt m+1$. Squaring, this is $72m+9\geq64m+16\sqrt m+1$, that is $8(\sqrt m-1)^2\geq0$.

**Items 1, 1a and 1b.** These follow from a result that is itself recent. Write $s^-$ for the sum of the squares of the negative adjacency eigenvalues. Liu, Tang and Zhang announced a proof that both $s^-$ and its positive counterpart are at least $n-1$ for every connected graph, a conjecture of Elphick, Farber, Goldberg and Wocjan. Only $s^-\geq n-1$ is needed here. Their paper is a preprint, so the three items are proved here only relative to it. [Preprint](https://arxiv.org/abs/2607.18031)

Grant $s^-\geq n-1$. The squares of all eigenvalues sum to $2m$, so the squares of the positive eigenvalues sum to at most $2m-n+1$. We also use two facts about $\lambda_2$.

- $\lambda_2\geq-1$, by interlacing with an edge, which is an induced subgraph with eigenvalues $1$ and $-1$.
- $\lambda_2\leq n/2-1$. This bound is known (it is usually credited to Hong); here is a proof. Every graph $H$ on $n$ vertices has smallest adjacency eigenvalue at least $-n/2$: if $x$ is a unit eigenvector for it, $P$ is the set of vertices where $x$ is positive and $Q$ is the rest, then edges inside $P$ or inside $Q$ contribute nonnegative terms to $x^{\mathsf T}A_Hx$, so

$$x^{\mathsf T}A_Hx\geq-2\sum_{u\in P}\lvert x_u\rvert\sum_{v\in Q}\lvert x_v\rvert\geq-2\sqrt{\lvert P\rvert\,\lvert Q\rvert}\,\lVert x_P\rVert\,\lVert x_Q\rVert\geq-\sqrt{\lvert P\rvert\,\lvert Q\rvert}\geq-\frac n2.$$

  Now write the adjacency matrix of $G$ as $(J-I)-\bar A$, where $J$ is the all-ones matrix and $\bar A$ is the adjacency matrix of the complement. The second largest eigenvalue of $J-I$ is $-1$, so Weyl's inequality gives $\lambda_2(G)\leq-1-\lambda_{\min}(\bar A)\leq n/2-1$.

With these, there are two cases.

- If $\lambda_2\geq0$, then $\lambda_1^2+\lambda_2^2\leq2m-n+1$, so $\lambda_1^2+(\lambda_2+1)^2\leq2m-n+1+2\lambda_2+1\leq2m$.
- If $\lambda_2<0$, then $\lambda_1^2\leq2m-n+1$ and $(\lambda_2+1)^2\leq1\leq n-1$, so again $\lambda_1^2+(\lambda_2+1)^2\leq2m$. (This case occurs only for complete graphs.)

This is item 1a. Since $\lambda_2+1\geq0$, the inequality $2\lambda_1(\lambda_2+1)\leq\lambda_1^2+(\lambda_2+1)^2$ gives item 1b, and then $R\geq m/\lambda_1\geq\lambda_2+1$ by the paper's Theorem 2, which is item 1. The paper itself notes that 1a implies 1b implies 1; the new step is that 1a follows from the square-energy bound. `item1_steps.py` checks the ingredients on every small graph.

**Item 3.** Let $N=D^{-1/2}AD^{-1/2}$ be the normalised adjacency matrix, where $D$ is the diagonal matrix of degrees. It has the same rank as the adjacency matrix, and its eigenvalues $\nu_i$ lie between $-1$ and $1$. Therefore

$$\mathrm{rk}\geq\sum_i\nu_i^2=\mathrm{tr}(N^2)=2\sum_{uv\in E}\frac{1}{d_ud_v}.$$

By the Cauchy–Schwarz inequality, $R^2\leq m\sum_{uv\in E}1/(d_ud_v)$, so $\mathrm{rk}\geq2R^2/m$. Finally $m\leq\lambda_1R$, the paper's Theorem 2, gives $2R^2/m\geq2R/\lambda_1$, which is the claim. Equality throughout forces every nonzero $\nu_i$ to be $1$ or $-1$. For a connected graph the eigenvalue $1$ of $N$ is simple, and the $\nu_i$ sum to $\mathrm{tr}\,N=0$, so $-1$ occurs exactly once and the rank is 2. Moreover $-1$ is an eigenvalue of $N$ only when the graph is bipartite, and a connected bipartite graph that is not complete bipartite contains an induced path on four vertices, which has rank 4. So the graph is complete bipartite, and complete bipartite graphs do give equality. `item3_steps.py` checks the three inequalities of this chain separately on every small graph.

**Item 4.** For $n=2$ both sides equal 1. Let $n\geq3$, let $u$ be a vertex of maximum degree $\Delta$, and let $d_2$ be the second largest degree. The adjacency matrix is the sum of the adjacency matrix of the star at $u$, whose largest eigenvalue is $\sqrt\Delta$, and that of $G-u$. By Weyl's inequality,

$$\lambda_1(G)\leq\sqrt\Delta+\lambda_1(G-u).$$

Every vertex of $G-u$ has degree at most $d_2$, so $\lambda_1(G-u)\leq d_2$, and $d_2\leq\mu_2$ by the theorem of Li and Pan on the second largest Laplacian eigenvalue. Finally $\sqrt\Delta\leq\sqrt{n-1}\leq R$ by the Bollobás–Erdős bound. Together, $\lambda_1\leq R+\mu_2$. `item4_steps.py` checks the five inequalities separately on every small graph. An earlier proof by others uses the same ingredients; see the section on prior work.

**Item 5.** The largest Laplacian eigenvalue of a graph is at most its number of vertices, because the Laplacians of a graph and of its complement are positive semidefinite and sum to $nI-J$. So if $m\geq n$, then $\mu_2\leq\mu_1\leq n$ and $\mathrm{rk}\leq n$, giving $\mu_2+\mathrm{rk}\leq2n\leq2m$.

Otherwise $G$ is a tree $T$. The rank of a tree is twice its matching number (Cvetković and Gutman), so $\mathrm{rk}\leq2\lfloor n/2\rfloor$. We claim $\mu_2\leq\lfloor n/2\rfloor+1$ for $n\geq3$. Let $v$ be a centroid of $T$, so every component of $T-v$ has at most $\lfloor n/2\rfloor$ vertices. Delete the row and column of $v$ from the Laplacian of $T$. By Cauchy interlacing, $\mu_2$ is at most the largest eigenvalue of what remains. That matrix is block diagonal with one block per component $C$ of $T-v$, and the block of $C$ is the Laplacian of $C$ with $1$ added on the diagonal at the neighbour $u$ of $v$. This block is in turn the Laplacian of the tree $C^+$, obtained from $C$ by hanging a new leaf on $u$, with the row and column of the new leaf deleted. Its largest eigenvalue is therefore at most $\mu_1(C^+)$, which is at most the number of vertices of $C^+$, that is at most $\lfloor n/2\rfloor+1$.

So $\mu_2+\mathrm{rk}\leq3\lfloor n/2\rfloor+1$, and this is at most $2n-2=2m$ for every odd $n\geq3$ and every even $n\geq6$. The remaining trees are $K_2$ ($0+2=2$), the path on four vertices ($2+4=6$) and the star on four vertices ($1+2\leq6$). A proof outline by others predates this one; see the section on prior work.

**Item 6(ii).** Two standard facts are used: adding edges or vertices to a graph cannot decrease the $i$-th largest Laplacian eigenvalue for any $i$, and deleting a vertex interlaces eigenvalues (for the adjacency matrix $\lambda_2(G)\leq\lambda_1(G-v)$; for the Laplacian, $\mu_2(G)$ is at least the second largest eigenvalue of the Laplacian with the row and column of $v$ deleted). `item6ii_cases.py` runs the finite checks quoted below.

For $n=2$ the claim reads $0\geq-3$. Let $n\geq3$, so $\mu_2\geq1$ because $G$ contains a path on three vertices.

1. If $\lambda_2\leq0$, then $\mu_2^2\geq1\geq4\lambda_2+1$.
2. If $\lambda_2\geq2$, the paper's Theorem 1, $\mu_2\geq\lambda_2+1$, gives $\mu_2^2\geq\lambda_2^2+2\lambda_2+1\geq4\lambda_2+1$.
3. Otherwise $0<\lambda_2<2$, so $4\lambda_2+1<9$ and it is enough to show $\mu_2\geq3$ wherever possible.

   - *Two vertices of degree at least 3.* Pick three edges at each, including the edge between them for both if they are adjacent. Their union is one of seven small graphs, according to whether the two vertices are adjacent and how many neighbours they share, and each has $\mu_2\geq3$. So $\mu_2(G)\geq3$.
   - *No vertex of degree at least 3.* Then $G$ is a path or a cycle. For a path, $\mu_2=2+2\cos(2\pi/n)$, which is at least 3 for $n\geq6$, and $n=3,4,5$ are checked directly. For a cycle, $\mu_2\geq2+2c$ and $\lambda_2=2c$ with $c=\cos(2\pi/n)$, and $(2+2c)^2-8c-1=4c^2+3>0$.
   - *Exactly one vertex of degree at least 3.* Call it $h$. Then $G-h$ is a disjoint union of paths, each joined to $h$ at one end (a leg) or at both ends (a petal). Let $L$ be the largest number of vertices in one of these paths. If $L=1$ the graph is a star and $\lambda_2=0$. If $L\geq6$, delete the row and column of $h$ from the Laplacian: the block of the longest path has second largest eigenvalue $2+2\cos\frac{4\pi}{2L+1}$ for a leg and $2+2\cos\frac{2\pi}{L+1}$ for a petal, both above 3, so $\mu_2\geq3$. If $2\leq L\leq5$, then $\lambda_2\leq\lambda_1(G-h)=2\cos\frac{\pi}{L+1}$, and $G$ contains either the spider with legs of lengths $L,1,1$ or the cycle on $L+1$ vertices with one pendant vertex. For $L=2,3,4,5$ these eight graphs have $\mu_2$ equal to $2.311,\ 3,\ 3.360,\ 3.564$ (spiders) and $3,\ 2.689,\ 3.618,\ 3.414$ (cycles with a pendant vertex), each at least the required $\sqrt{8\cos\frac{\pi}{L+1}+1}=2.236,\ 2.580,\ 2.734,\ 2.816$.

Equality holds for stars.

**Item 6(iv), second half.** Write $b(r)=\tfrac32\sqrt r+1-\tfrac32\sqrt2$, so the claim is $R\geq b(\mathrm{rk})$. For $K_2$ it is an equality. The proof has a human part, a lower bound for $R$ in terms of the rank, and two computer parts: the exhaustive run over graphs with at most 10 vertices reported under "Exhaustive data", and about 44,000 evaluations of an explicit formula.

*A lower bound from the rank.* Let $G$ be connected with $n\geq3$ vertices and rank $r$, and put $N=n-1$. Define

$$\varphi(N)=\min_{x,y}\Bigl[\frac1{\sqrt{xy}}+\frac{x-1}{2\sqrt{xN}}+\frac{y-1}{2\sqrt{yN}}\Bigr],\qquad c(N)=\min_{2\leq t\leq N}\Bigl[\frac1t+\frac{t-2}{2\sqrt{tN}}\Bigr],$$

where the first minimum is over integers $1\leq x,y\leq N$ other than $x=y=1$. Then there is an integer $a$ with $0\leq a\leq r/2$ such that

$$R\geq a\,\varphi(N)+(r-2a)\,c(N)+\frac{n-r}{2\sqrt N}.$$

To see this, recall that a symmetric matrix of rank $r$ has a nonsingular principal submatrix of order $r$. So there is a set $W$ of $r$ vertices whose induced subgraph has nonzero determinant. Some term of that determinant is nonzero, which gives a permutation $\sigma$ of $W$ with $v$ adjacent to $\sigma(v)$ for every $v$. Its cycles of length two are edges and its longer cycles are cycles of $G$, so $W$ is covered by vertex-disjoint edges and cycles of $G$. Let $a$ be the number of edges in this cover; the cycles cover the other $r-2a$ vertices.

Now share $R$ among the vertices: $R=\sum_vs_v$ with $s_v=\tfrac12\sum_{u\sim v}(d_ud_v)^{-1/2}$. Every degree is at most $N$.

- A vertex $v$ outside $W$ has $s_v\geq\tfrac12\sqrt{d_v/N}\geq1/(2\sqrt N)$.
- For an edge $uv$ of the cover, with degrees $x$ and $y$, the edge itself contributes $1/\sqrt{xy}$ to $s_u+s_v$ and each of the other $x-1$ and $y-1$ edges contributes at least $1/(2\sqrt{xN})$ or $1/(2\sqrt{yN})$. Since $n\geq3$, not both degrees are 1. So $s_u+s_v\geq\varphi(N)$.
- For a cycle $v_1,\dots,v_k$ of the cover, with degrees $x_i\geq2$, the same count gives $\sum_is_{v_i}\geq\sum_i(x_ix_{i+1})^{-1/2}+\sum_i(x_i-2)/(2\sqrt{x_iN})$. Let $t$ be the geometric mean of the $x_i$. The first sum is at least $k/t$ by the inequality of arithmetic and geometric means. The function $x\mapsto(x-2)/\sqrt x$ is convex in $\log x$ for $x\geq2$, so the second sum is at least $k(t-2)/(2\sqrt{tN})$. Together, $\sum_is_{v_i}\geq k\,c(N)$.

Adding up gives the bound.

*Finishing.* Suppose $R<b(r)$. By Bollobás–Erdős, $\sqrt N\leq R$, so $N<b(r)^2$.

- If $r\leq8$, then $N<b(8)^2<9.75$, so $G$ has at most 10 vertices and is covered by the exhaustive run.
- If $9\leq r\leq295$, graphs with at most 10 vertices are again covered by the exhaustive run. For $n\geq11$, `rank_bound_scan.py` evaluates the right side of the bound for every pair $(r,n)$ with $n\geq r$ and $n-1<b(r)^2$, and for the two extreme values $a=0$ and $a=\lfloor r/2\rfloor$ (the bound is linear in $a$). In all 43,984 cases it is at least $b(r)$; the smallest slack is $0.014$, at $r=n=12$. Two features matter in the tightest cases: for $r=n=10$ the formula alone falls short by $0.03$ and the exhaustive run is needed, and for $r=n=11$ the bound survives only because $a$ is an integer, so that at most ten of the eleven vertices are covered by edges.
- If $r\geq296$, a closed form suffices. Splitting off the negative terms and applying the inequality of arithmetic and geometric means to the rest gives $\varphi(N)\geq3(4N)^{-1/3}-N^{-1/2}$ and $c(N)\geq3(16N)^{-1/3}-(2N)^{-1/2}$. Both $\varphi(N)/2$ and $c(N)$ are therefore at least $\psi(N)=\tfrac32(4N)^{-1/3}-\tfrac12N^{-1/2}$, which is decreasing in $N$. Write $b=b(r)$, so that $r>\tfrac49b^2$, and note that $\psi(b^2)>0$. Then

$$R\geq r\,\psi(N)\geq r\,\psi(b^2)>\tfrac49b^2\,\psi(b^2)=\tfrac23\,4^{-1/3}\,b^{4/3}-\tfrac29\,b,$$

  and the right side is at least $b$ once $b\geq4\,(11/6)^3\approx24.65$, which holds for $r\geq296$. This contradicts $R<b$.

`rank_bound_selftest.py` checks a consequence of the lower bound, namely that $R$ is at least the smaller of the two extreme values of the right side, on every connected graph with at most 10 vertices, and confirms that the floating-point rank is unambiguous there: eigenvalues counted as zero are below $10^{-13}$ and the smallest one counted as nonzero is above $0.005$. The idea of sharing the Randić index among the edges of a matching comes from a paper of Akbari, Ghasemi Nezhad, Ghazizadeh, Haslegrave and Tohidi on the Randić index and the matching number; using a cover by edges and cycles of a nonsingular induced subgraph instead of a matching is what makes the bound strong enough here.

**Item 6(iii).** Equality holds for $K_2$. Like the previous item, the proof has a human part and a small computer part: the exhaustive run for graphs with at most 9 vertices, and three checks on a list of 23 graphs with 10 vertices.

*Reductions.* The item holds whenever $\Delta\geq4$, because $\mu_1\geq\Delta+1$ (Grone and Merris) and $\lambda_2\leq\Delta$, and $(\Delta+1)^2\geq4\Delta+8$ once $\Delta\geq4$.

Paths and cycles satisfy it too. For an even cycle $\mu_1=4$ and $\lambda_2<2$. For an odd cycle, with $c=\cos(\pi/n)$, we have $\mu_1=2+2c$ and $4\lambda_2+8=16c^2$, and $2+2c\geq4c$. For the path, $\mu_1=2+2\cos(\pi/n)$ and $\lambda_2=2\cos\frac{2\pi}{n+1}$, and the claim reduces to $\sqrt2\,\sin\frac{\pi}{2n+2}\geq\sin\frac{\pi}{2n}$. That is an equality for $n=2$, and for $n\geq3$ it holds because $\sin(tx)\leq t\sin x$ whenever $t\geq1$ and $0<tx\leq\pi$, and $(n+1)/n\leq\sqrt2$.

So let $\Delta=3$. Then $\lambda_2<\lambda_1\leq3$, so the item holds if $\mu_1^2\geq20$. Graphs with at most 9 vertices are covered by the exhaustive run. What remains is the case

$$\Delta=3,\qquad\mu_1<\sqrt{20},\qquad n\geq10.$$

*The list.* Let $\mathcal C$ be the set of connected graphs on 10 vertices with maximum degree at most 3 and $\mu_1<\sqrt{20}$. Deleting vertices or edges does not increase $\mu_1$: deleting an edge subtracts a positive semidefinite matrix from the Laplacian, and deleting a vertex amounts to deleting its edges and then dropping an isolated vertex, which only removes a zero eigenvalue. So every connected induced subgraph of $G$ on 10 vertices belongs to $\mathcal C$. The list is short: of the 1,733 connected graphs on 10 vertices with maximum degree at most 3, only 23 have $\mu_1<\sqrt{20}$.

Call the *type* of a vertex its degree together with the sorted list of the degrees of its neighbours. `item6iii_local.py` builds $\mathcal C$ and checks three facts, the last two in exact rational arithmetic. It also certifies in exact arithmetic that each of the 1,710 graphs it leaves out has $\mu_1\geq\sqrt{20}$, so no member of $\mathcal C$ is missed.

- (A) Every graph in $\mathcal C$ has radius at least 4.
- (B) Every graph in $\mathcal C$ with a vertex of degree 3 has $\mu_1^2\geq17.9$. The smallest certified lower bound for $\mu_1$ is $4.2357$, against $\sqrt{17.9}=4.2308$.
- (C) There are positive weights $f(t)$, one for each of the 14 types $t$ that occur, such that every vertex $v$ of every graph in $\mathcal C$ satisfies $\sum_{u\sim v}f(\mathrm{type}(u))\leq\tfrac{99}{40}\,f(\mathrm{type}(v))$. The weights are listed in the script; 36 different local pictures occur, and the largest ratio is $1304/527\approx2.4744$.

*Step 1: a ball of radius 3 has at most 9 vertices.* Suppose the ball around $v$ has at least 10. Take the first 10 vertices in breadth-first order from $v$. Breadth-first order lists vertices by distance from $v$, so all 10 lie in the ball. Each of them has its breadth-first parent among them, so they induce a connected subgraph in which every vertex is within distance 3 of $v$. That subgraph is in $\mathcal C$ and has radius at most 3, contradicting (A).

*Step 2: a bound on the spectral radius.* We show $\lambda_1\leq99/40$. Fix a vertex $v$. By Step 1 the ball of radius 3 around $v$ has at most 9 vertices, and since $G$ is connected with at least 10 vertices we can add neighbouring vertices one at a time to get a set $S$ of exactly 10 vertices that contains the ball and induces a connected subgraph $H$. Then $H$ is in $\mathcal C$. Every vertex within distance 2 of $v$ has all its neighbours in $S$, so it has the same degree in $H$ as in $G$. Therefore $v$ and each of its neighbours have the same type in $H$ as in $G$. Put $w_v=f(\mathrm{type}(v))$, with types taken in $G$. Applying (C) to $v$ in $H$ gives $\sum_{u\sim v}w_u\leq\tfrac{99}{40}w_v$. This holds at every vertex, so $Aw\leq\tfrac{99}{40}w$ entrywise with $w$ positive, and pairing with the Perron vector gives $\lambda_1\leq99/40$.

*Step 3: a bound on the Laplacian.* We show $\mu_1^2\geq17.9$. Take the first 10 vertices in breadth-first order from a vertex of degree 3. They include that vertex and its three neighbours, and they induce a connected subgraph, which is therefore a graph in $\mathcal C$ with a vertex of degree 3. By (B) and monotonicity, $\mu_1(G)^2\geq17.9$.

*Conclusion.* For the remaining case,

$$\mu_1^2\geq17.9=4\cdot\tfrac{99}{40}+8\geq4\lambda_1+8\geq4\lambda_2+8.$$

So when $\Delta=3$, $\mu_1<\sqrt{20}$ and $n\geq10$, the stronger inequality with $\lambda_1$ in place of $\lambda_2$ holds. It fails for smaller graphs such as $K_4$. In this range the constant 8 cannot be raised above 9: for two triangles joined by a path attached at one vertex of each, the difference $\mu_1^2-4\lambda_2-8$ is $1.000002$ with 30 inner vertices and decreases towards 1 as the path grows, consistent with $\lambda_2\to\sqrt5$ and $\mu_1\to2+\sqrt5$. The bound $17.9$ in (B) is correspondingly close to the apparent infimum $9+4\sqrt5\approx17.94$.

*Cross-checks.* `subcubic_small_mu1.py` generates every connected graph with maximum degree at most 3 and $\mu_1<\sqrt{20}$ one vertex at a time, which is possible because the class is closed under deleting a vertex that leaves the graph connected. `subcubic.py` checks the item by brute force on all graphs of maximum degree at most 3 up to 16 vertices. Neither is needed for the proof; both agree with it.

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

**The counterexample to item 2.** Among all connected graphs with at most 11 vertices, exactly one violates $\lambda_2\leq\mu_1-2$: graph6 string ``J?`CQGoiAg?``, which is two copies of $K_4$ minus an edge joined by a path with three inner vertices, the path being attached at a vertex of degree 2 in each copy. It has $\lambda_2\approx2.6412$ and $\mu_1\approx4.6180$. The counterexample is not ours: it was published by Sulaymon Sadullo in November 2026, together with the fact that the inequality fails for every order from 11 on (see prior work). What the exhaustive run adds is that it is the smallest counterexample and the only one of its order. Lengthening the path keeps the violation: for 3 to 40 inner vertices the gap $\mu_1-2-\lambda_2$ stays negative and decreases towards about $-0.077$.

**Data for item 6(iv), second half.** `rank_vs_randic.py` records the smallest Randić index for each rank over all connected graphs with at most 10 vertices. This is the exhaustive run the proof above relies on.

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

The tightest cases are the triangle (rank 3) and the triangle with a pendant vertex (rank 4). Within this range the smallest Randić index grows roughly linearly with the rank while the bound grows like its square root, so the margin widens.

`anneal_rank_randic.py` is a heuristic search for larger counterexamples, run before the proof was found. Simulated annealing over connected graphs on 11, 12, 14, 16, 20 and 26 vertices found no violation; the smallest margins it reached were $+0.80$, $+0.87$, $+1.15$, $+1.45$, $+2.08$ and $+3.33$. Annealing does not find true minima, so these figures are upper bounds on the smallest margin at each order, not evidence of what the minimum is.

## Reproduce

The scripts need Python 3 with numpy, and `nauty-geng` from the nauty package. `tree_check.py` also needs networkx and `nauty-gentreeg`. Run them from this folder, since the helper scripts import `exhaustive_check.py`.

```sh
python3 exhaustive_check.py 10 64 2   # all 11,716,571 connected graphs on 10 vertices, in 64 parts, 2 processes
python3 exhaustive_check.py 11 2048 4 # all graphs on 11 vertices, 4 processes; about an hour
python3 rank_vs_randic.py 10 2        # smallest Randic index per rank, up to 10 vertices, 2 processes
python3 tree_check.py 17              # mu_2 <= ceil(n/2) and item 5 on every tree up to 17 vertices
python3 item1_steps.py 9              # the ingredients behind items 1, 1a, 1b, up to 9 vertices
python3 item3_steps.py 9              # the three steps of the proof of item 3, up to 9 vertices
python3 item4_steps.py 9              # the five inequalities in the proof of item 4, up to 9 vertices
python3 item6ii_cases.py              # the finite checks in the proof of item 6(ii); needs networkx
python3 subcubic.py 16 4              # item 6(iii) on all graphs of maximum degree 3 up to 16 vertices, 4 processes
python3 item6iii_local.py             # the three checks in the proof of item 6(iii); needs networkx; output in results_item6iii_local.txt
python3 subcubic_small_mu1.py 30      # cross-check of item 6(iii) up to 30 vertices; needs nauty-labelg
python3 rank_bound_scan.py 295        # the arithmetic in the proof of item 6(iv), second half
python3 rank_bound_selftest.py 10     # the lower bound of that proof on every graph up to 10 vertices
python3 anneal_rank_randic.py 11 12 14 16 20 26   # heuristic search for item 6(iv), second half
```

`results_n2_to_5.txt`, `results_n6_to_10.txt` and `results_n11.txt` are the raw outputs behind the first table and the orders below it. Eigenvalues are computed in double precision; a violation is counted when a margin is below $-10^{-9}$, and an eigenvalue is treated as zero for the rank when its absolute value is below $10^{-7}$. The one violation found has margin $-0.0232$, far from that threshold.

## Prior work

The paper appeared in early November 2026 and several items were taken up in public within days. This is what we know of, from pages read on 2 December 2026. We read the pages cited, not the Lean files they point to.

- **Item 2.** The counterexample is due to Sulaymon Sadullo (repository `Sulayman22S/gap-is-one`, November 2026). That repository states that the inequality fails on 11 vertices and on every larger order, and that the constant 1 in $\lambda_2\leq\mu_1-1$ cannot be improved, with a Lean proof. The exhaustive run here adds only that nothing smaller exists and that the graph is unique at order 11.
- **Item 3.** It follows from a theorem of Arizmendi and Arizmendi: the energy of a graph, the sum of the absolute values of its adjacency eigenvalues, is at least $2R$. The energy is at most $\mathrm{rk}\cdot\lambda_1$. The proof above is a different and self-contained argument.
- **Item 4.** Proved earlier in the issue tracker of `the-omega-institute/trureturing` (issue 26532, opened 4 November 2026 and closed 13 November citing a Lean formalisation). Its outline uses the same three ingredients in a slightly different form.
- **Item 5.** A proof outline by reduction to trees was posted in the same tracker (issue 26564, 4 November 2026). The issue was still open when we read it.
- **Items 6(i) and 6(iv), first half.** Issue 29416 of the same tracker records these two as covered and lists 6(ii), 6(iii) and the second half of 6(iv) as unresolved.
- **Items 1, 1a, 1b, 6(ii), 6(iii) and 6(iv), second half.** We found no earlier proof. Issue 26398 of the same tracker took up item 1 and was closed without a result. This describes our search, not the literature.

## References

- S. Akbari, S. Ghasemi Nezhad, R. Ghazizadeh, J. Haslegrave, E. Tohidi, Lower bounds for the Randić index in terms of matching number, preprint arXiv:2402.12884 (2024).
- G. Arizmendi, O. Arizmendi, Energy of a graph and Randić index, Linear Algebra Appl. 609 (2021) 332–338.
- B. Bollobás, P. Erdős, Graphs of extremal weights, Ars Combin. 50 (1998) 225–233. ($R\geq\sqrt{n-1}$.)
- D. Cvetković, I. Gutman, The algebraic multiplicity of the number zero in the spectrum of a bipartite graph, Mat. Vesnik 9 (1972) 141–150. (Rank of a tree.)
- O. Favaron, M. Mahéo, J.-F. Saclé, Some eigenvalue properties in graphs (conjectures of Graffiti II), Discrete Math. 111 (1993) 197–220. ($m\leq\lambda_1R$.)
- R. Grone, R. Merris, The Laplacian spectrum of a graph II, SIAM J. Discrete Math. 7 (1994) 221–229. ($\mu_1\geq\Delta+1$.)
- Y. Hong, A bound on the spectral radius of graphs, Linear Algebra Appl. 108 (1988) 135–139. ($\lambda_1^2\leq2m-n+1$.)
- J.-S. Li, Y.-L. Pan, A note on the second largest eigenvalue of the Laplacian matrix of a graph, Linear Multilinear Algebra 48 (2000) 117–121. ($\mu_2\geq d_2$ for connected graphs with at least three vertices.)
- Y. Liu, Q. Tang, S. Zhang, The positive and negative square-energy conjecture, preprint arXiv:2607.18031 (2026). ($\min(s^+,s^-)\geq n-1$.)

## Status

Nothing here has been peer reviewed. The proofs are short enough to check by hand. Each proof has had one independent read-through, which found no failing step and reproduced the computations up to 8 or 9 vertices; the three finite checks behind item 6(iii) were reproduced by three independently written programs. Only the proofs of items 6(ii), 6(iii) and the second half of 6(iv), and the derivation of items 1, 1a and 1b, appear to be new, and even that rests on a search that may have missed something. The proofs of item 6(iii) and of the second half of item 6(iv) depend on computations that the scripts here reproduce: the exhaustive runs to 9 and 10 vertices, the arithmetic scan, and the checks on the 23 graphs. The note and scripts were prepared with assistance from Claude.
