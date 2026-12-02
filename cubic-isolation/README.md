# 3-path isolation in cubic graphs with triangles: a max-cut bound

A note on the conjecture of Yin, An and Wu that every cubic graph $G$ of order $n$ satisfies $\iota_1(G) \le n/4$.

The conjecture remains OPEN. As of 2 December 2026 it is open for the cubic graphs that contain a triangle, an induced claw and an induced 6-cycle; all other cubic graphs are covered by earlier results (Section 1). This note proves it for a new class of such graphs. It does not settle the conjecture.

Summary.

1. Theorem A. Every connected cubic graph $G \ne K_4$ of order $n$ satisfies $\iota_1(G) \le \lfloor (n+w)/4 \rfloor$. Here $w = w(G)$ counts the triangle blocks of $G$ that are not good (Section 2). So the conjecture holds when $w \le 1$, and when $w \le 3$ and $4 \mid n$.
2. In particular the conjecture holds for every connected cubic graph with exactly one triangle. It also holds when the only triangles are the two triangles of a single diamond.
3. Theorem B. An explicit infinite family with $w = 0$. Its members contain a triangle, an induced claw and an induced 6-cycle, so none of the earlier theorems covers them.
4. Proposition C (diamond reduction). A smallest counterexample has no diamond whose two tips have distinct, non-adjacent outer neighbours.
5. Conjecture M, a stronger statement about maximum cuts. It is a conjecture, supported by computation only.

The method is the one Büyükçolak and Yetgin used for triangle-free cubic graphs: take a maximum cut, bound the total domination number of the cut subgraph, and keep the smaller half of a total dominating set. We replace the Lam–Wei bound by the Henning–Yeo bound and control its penalty terms.

Contents: [1. Status](#1-the-conjecture-and-its-status) · [2. Definitions](#2-definitions) · [3. Results](#3-results) · [4. Tools](#4-tools) · [5. Max-cut lemmas](#5-max-cut-lemmas) · [6. Proof of Theorem A](#6-proof-of-theorem-a) · [7. The family](#7-proof-of-theorem-b-the-family) · [8. Proposition C](#8-proof-of-proposition-c) · [9. Conjecture M](#9-conjecture-m) · [10. Computer checks](#10-computer-checks) · [Reproduce](#reproduce) · [Prior work](#prior-work) · [Status](#status)

## 1. The conjecture and its status

A set $S$ of vertices of a graph $G$ is $K_ {1,2}$-isolating if $G - N[S]$ has maximum degree at most 1. Equivalently, $G - N[S]$ contains no path on three vertices. The least size of such a set is the $K_ {1,2}$-isolation number $\iota_1(G)$. It is also called the 3-path isolation number and written $\iota(G, P_3)$.

Conjecture (Yin, An and Wu, 2024). Every cubic graph $G$ of order $n$ satisfies $\iota_1(G) \le n/4$.

The parameter is additive over components, so it suffices to treat connected graphs. The complete graph $K_4$ has $\iota_1 = 1 = n/4$.

Known cases for connected cubic graphs:

- claw-free cubic graphs: Yin, An and Wu (2024), who stated the conjecture;
- cubic graphs without an induced 6-cycle: Bartolo, Borg and Scicluna. Their first paper treats subcubic graphs without induced 6-cycles. Their second paper proves the bound $\lfloor (n+1)/4 \rfloor$ for all connected graphs without induced 6-cycles, which is $\lfloor n/4 \rfloor$ when $n$ is even;
- bipartite cubic graphs: Boyer and Goddard (2025), through independent isolation;
- triangle-free cubic graphs: Büyükçolak and Yetgin, [arXiv:2611.39474](https://arxiv.org/abs/2611.39474) (29 November 2026);
- earlier special cases (girth at least 7; triangle-free without induced 6-cycles; no 6-cycle, or no induced 5-cycle and no induced 6-cycle) are contained in the above. They are due to Zhang and Wu, to Wei, Zhang and Zhao, and to Huang, Zhang and Jin.

So a counterexample must contain a triangle, an induced claw and an induced 6-cycle. Büyükçolak and Yetgin point this out in their Section 4. We found no later work on the remaining case; see [Prior work](#prior-work).

## 2. Definitions

Throughout, $G$ is a connected cubic graph of order $n$ and $G \ne K_4$. Distances are measured in $G$. The distance between two vertex sets is the least distance between a vertex of one and a vertex of the other. For a vertex set $Y$, $N[Y]$ is $Y$ together with all neighbours of vertices of $Y$.

### Blocks

Lemma 0 (triangles in a cubic graph).

- (a) Two distinct triangles share 0 or 2 vertices.
- (b) Two triangles that share an edge $m_1 m_2$ form a diamond (a copy of $K_4$ minus an edge) on $m_1, m_2, t_1, t_2$. We call $m_1, m_2$ its middle vertices and $t_1, t_2$ its tips. The tips are not adjacent. Each tip $t_i$ has exactly one neighbour $s_i$ outside the diamond, its outer neighbour. No third triangle meets a diamond.
- (c) A triangle that lies in no diamond is isolated. Each vertex $x$ of an isolated triangle $T$ has exactly one neighbour $o(x)$ outside $T$, its outer neighbour, and the three outer neighbours are distinct.
- (d) Diamonds and isolated triangles are called blocks. Distinct blocks are vertex-disjoint.

Proof. (a) A vertex lying in two triangles that share only that vertex has degree at least 4. (b) If $t_1 \sim t_2$ then the four vertices induce $K_4$, a component of $G$, so $G = K_4$. A triangle through $m_1$ lies in $N[m_1] = \{m_1, m_2, t_1, t_2\}$ and avoids the non-edge $t_1 t_2$, so it is one of the two triangles of the diamond; the same holds for $m_2$. A triangle through $t_1$ uses two adjacent neighbours of $t_1$. These are $m_1, m_2$ (a diamond triangle) or $m_i, s_1$, and $s_1 \sim m_i$ would force $s_1 = t_2$. (c) If $o(x) = o(y)$ then $x, y, o(x)$ is a second triangle on the edge $xy$. (d) Two blocks sharing a vertex contain two triangles sharing a vertex, hence an edge by (a), so both lie in one diamond. ∎

### Free, tame, good

- An isolated triangle is free if two of its outer neighbours are adjacent.
- An isolated triangle is tame if two of its outer neighbours have no common neighbour.
- A diamond is tame if its tips have the same outer neighbour ($s_1 = s_2$) or non-adjacent outer neighbours.
- A block is good if it is a tame diamond, or a free triangle, or a tame isolated triangle whose distance to every other block is at least 4, free triangles excepted.
- $w(G)$ is the number of blocks that are not good, and $\beta(G)$ is the number of blocks.

Triangle-free graphs have $w = \beta = 0$.

### Cuts

A cut is a partition $V(G) = A \cup B$. Let $F$ be the spanning subgraph formed by the edges between $A$ and $B$ (the cut subgraph) and $R$ the spanning subgraph formed by the other edges. Let $L$ be the set of vertices incident with an edge of $R$. When $R$ is a matching and $v \in L$, write $r(v)$ for the other end of the $R$-edge at $v$.

Switching a vertex set $X$ moves every vertex of $X$ to the other side. It changes the cut size by $e_R(X, \overline{X}) - e_F(X, \overline{X})$, the number of edges of $R$ leaving $X$ minus the number of edges of $F$ leaving $X$. A cut is maximum if no partition has more cut edges.

A set $D$ is a total dominating set (TDS) of a graph without isolated vertices if every vertex has a neighbour in $D$. The least size of a TDS is the total domination number $\gamma_t$.

## 3. Results

Theorem A. Let $G \ne K_4$ be a connected cubic graph of order $n$ and let $w = w(G)$. Then $G$ has a maximum cut whose cut subgraph $F$ satisfies

$$
\gamma_t(F) \le \frac{n+w}{2} .
$$

Consequently

$$
\iota_1(G) \le \left\lfloor \frac{n+w}{4} \right\rfloor .
$$

Corollary 1. Every connected cubic graph satisfies $\iota_1(G) \le \lfloor (n+\beta)/4 \rfloor$, where $\beta$ is the number of blocks.

Corollary 2. The conjecture holds for every connected cubic graph with $w \le 1$, and for every connected cubic graph with $w \le 3$ and $4 \mid n$. In particular it holds for every connected cubic graph with at most one block. That means exactly one triangle, or exactly two triangles sharing an edge. When $4 \mid n$ it holds for every connected cubic graph with at most three blocks.

Proof of the corollaries. Corollary 1 follows from $w \le \beta$ (the case $G = K_4$ is direct). For Corollary 2 note that $n$ is even. If $n = 4q$ then $\lfloor (n+3)/4 \rfloor = q$. If $n = 4q+2$ then $\lfloor (n+1)/4 \rfloor = q$. ∎

Theorem B (an explicit family). Let $H$ be a connected cubic graph of girth at least 5 and let $X$ be a nonempty set of vertices of $H$ that are pairwise at distance at least 4. Let $G$ be obtained from $H$ by replacing every $x \in X$ by a triangle: delete $x$, add a triangle $x_a x_b x_c$, and join $x_a$ to $a$, $x_b$ to $b$, $x_c$ to $c$, where $a, b, c$ are the neighbours of $x$. Then $G$ is a connected cubic graph of order $n = \lvert V(H) \rvert + 2 \lvert X \rvert$. Its blocks are the $\lvert X \rvert$ new triangles, $w(G) = 0$, and therefore $\iota_1(G) \le \lfloor n/4 \rfloor$. Moreover $G$ contains a triangle and an induced claw. It contains an induced 6-cycle if

- (i) some vertex of $X$ lies on a 5-cycle of $H$, or
- (ii) $H$ has a 6-cycle that avoids $X$.

In cases (i) and (ii) none of the earlier theorems listed in Section 1 applies to $G$. Case (i) occurs for every cubic graph of girth 5 with $X$ a single vertex on a 5-cycle; examples are the Petersen graph and the generalized Petersen graphs $GP(k,2)$ for odd $k \ge 5$ and even $k \ge 10$. Case (ii) occurs for the Heawood graph with $X$ a single vertex, since its 28 six-cycles do not all pass through one vertex. The condition in (i) or (ii) is needed: for the Pappus graph and a suitable set $X$ of three vertices, every 6-cycle of $H$ meets $X$ and $G$ has no induced 6-cycle (see the output of Part C).

Proposition C (diamond reduction). Let $G$ be a cubic graph containing a diamond with middle vertices $m_1, m_2$ and tips $t_1, t_2$ whose outer neighbours $s_1, s_2$ are distinct and non-adjacent. Let $G'$ be obtained from $G$ by deleting the four vertices of the diamond and adding the edge $s_1 s_2$. Then $G'$ is cubic, it is connected if $G$ is, and

$$
\iota_1(G) \le \iota_1(G') + 1 .
$$

Consequently a smallest counterexample to the conjecture contains no such diamond. In other words, let a connected cubic graph satisfy the conjecture, delete one of its edges $s_1 s_2$, and attach a diamond by joining its tips to $s_1$ and $s_2$; then the new graph satisfies the conjecture too.

## 4. Tools

T0 (from the proof of Theorem 4 of Büyükçolak and Yetgin). Let $A \cup B$ be a cut such that $R$ is a matching, and let $D$ be a TDS of $F$. Then $D \cap A$ and $D \cap B$ are both $K_ {1,2}$-isolating, so $\iota_1(G) \le \lfloor \gamma_t(F)/2 \rfloor$.

Proof. Every vertex of $B$ has a neighbour in $D$, and its neighbours in $F$ lie in $A$, so $B \subseteq N[D \cap A]$. Hence $G - N[D \cap A]$ is an induced subgraph of $G[A]$. Its edges are edges of $R$, which is a matching, so it has maximum degree at most 1. The same holds for $D \cap B$, and the smaller of the two has at most $\lvert D \rvert / 2$ vertices. ∎

HY (Henning and Yeo, Electron. J. Combin. 14 (2007) R65, Theorem 2). Let $H$ be a connected graph of order $m$ with minimum degree at least 2 and maximum degree at least 3. Call a vertex small if it has degree 2 and large otherwise. Every component $P$ of the subgraph induced by the small vertices is a path.

- $P$ is a 0-path if $\lvert P \rvert \equiv 0 \pmod 4$ and either the two ends of $P$ are adjacent to the same large vertex, or they are adjacent to two different large vertices that are adjacent to each other.
- $P$ is a 1-path if $\lvert P \rvert \ge 5$, $\lvert P \rvert \equiv 1 \pmod 4$ and the two ends of $P$ are adjacent to the same large vertex.
- $P$ is a 3-path if $\lvert P \rvert \equiv 3 \pmod 4$.

With $p_i$ the number of $i$-paths,

$$
\gamma_t(H) \le \frac{m + p_0 + p_1 + p_3}{2} .
$$

Its base case is the theorem of Lam and Wei (Util. Math. 72 (2007) 223–240) that $\gamma_t(H) \le m/2$ when $\delta(H) \ge 2$ and every component of the subgraph induced by the degree-2 vertices has at most two vertices. Büyükçolak and Yetgin used the Lam–Wei theorem.

Lemma LC (merging the ends of a 3-path). Let $H$ be a graph containing a path $u a b c v$ in which $a, b, c$ have degree 2, with $u \ne v$ and $u \not\sim v$. Let $H^\ast$ be obtained from $H - \{a,b,c\}$ by identifying $u$ and $v$ into one vertex $m$, and suppose $H^\ast$ has no isolated vertex. Then $\gamma_t(H) \le \gamma_t(H^\ast) + 2$.

Proof. Let $D^\ast$ be a TDS of $H^\ast$. In $H$ the vertex $a$ is adjacent only to $u, b$, the vertex $b$ only to $a, c$, and $c$ only to $b, v$. Every vertex $y \notin \{u, v, a, b, c\}$ has the same neighbours in $H$ as in $H^\ast$, except that a neighbour $m$ is replaced by $u$ or $v$ or both.

- Case $m \in D^\ast$. Put $D' = D^\ast \setminus \{m\}$. If $u$ has a neighbour in $D'$, let $D = D' \cup \{u, v, c\}$; otherwise let $D = D' \cup \{u, v, a\}$. A vertex outside the path that was dominated by $m$ is adjacent to $u$ or $v$, and both are in $D$. Any other vertex outside the path keeps its dominator in $D'$. The vertex $a$ is dominated by $u$, and $c$ by $v$. The vertex $b$ is dominated by $c$ or by $a$. In the first case $u$ is dominated by its neighbour in $D'$, and $v$ by $c$. In the second case $u$ is dominated by $a$. The vertex $m$ has a neighbour $y \in D'$ in $H^\ast$. This $y$ is not adjacent to $u$, so $y \sim v$, and $v$ is dominated.
- Case $m \notin D^\ast$. Every vertex outside the path keeps its dominator. Some $y \in D^\ast$ is adjacent to $m$ in $H^\ast$, so $y \sim u$ or $y \sim v$ in $H$. If $y \sim v$, let $D = D^\ast \cup \{a, b\}$. Then $u$ is dominated by $a$, the vertices $a$ and $c$ by $b$, the vertex $b$ by $a$, and $v$ by $y$. Otherwise $y \sim u$, and $D = D^\ast \cup \{b, c\}$ works symmetrically.

In all cases $D$ is a TDS of $H$ with $\lvert D^\ast \rvert + 2$ vertices. ∎

## 5. Max-cut lemmas

In this section $A \cup B$ is a maximum cut of $G$, with $F$, $R$ and $L$ as in Section 2. Maximality means that no switch increases the cut size:

$$
e_F(X, \overline{X}) \ge e_R(X, \overline{X}) \quad \text{for every } X \subseteq V(G). \qquad (\ast)
$$

Lemma L1. $R$ is a matching. Every vertex has degree 2 or 3 in $F$, and $L$ is the set of vertices of degree 2 in $F$. $F$ is connected and bipartite.

Proof. Taking $X = \{v\}$ in $(\ast)$ gives $d_F(v) \ge d_R(v)$, so $d_R(v) \le 1$. If $F$ had a component with vertex set $X \ne V(G)$, then $e_F(X, \overline{X}) = 0$ while $e_R(X, \overline{X}) \ge 1$ because $G$ is connected. ∎

Lemma L2 (structure of $F[L]$).

- (a) If $u v x$ is a path in $F[L]$, then $ux \in R$, so $u v x$ is a triangle.
- (b) Every component of $F[L]$ is a path with at most 4 vertices.
- (c) If $x z y$ is a component of $F[L]$ with middle vertex $z$, then $xy \in R$ and $r(z) \notin \{x, y\}$. So $xyz$ is a triangle. The neighbours of $x$ and $y$ in $F$ outside the component are not in $L$.
- (d) If $v_1 v_2 v_3 v_4$ is a component of $F[L]$, then $v_1 v_3, v_2 v_4 \in R$. So its vertex set is a diamond with middle vertices $v_2, v_3$ and tips $v_1, v_4$. The outer neighbours of the tips are not in $L$ and lie on opposite sides of the cut.
- (e) $F$ has maximum degree 3.

Proof. (a) The vertices $u$ and $x$ lie on the same side. Suppose $u \not\sim x$ and put $X = \{u, v, x\}$. The $R$-edge at $v$ stays on the side of $v$, which contains neither $u$ nor $x$. The $R$-edge at $u$ does not go to $v$ (an $F$-edge) or to $x$ (not adjacent), and similarly for $x$. These three $R$-edges are distinct because $R$ is a matching, so three $R$-edges leave $X$. Only two $F$-edges leave $X$: one at $u$ and one at $x$, as both $F$-edges at $v$ stay inside $X$. This contradicts $(\ast)$. So $u \sim x$, and since $u$ and $x$ are on the same side, $ux \in R$.

(b) $F[L]$ has maximum degree 2, so its components are paths and cycles, and cycles are even because $F$ is bipartite. A path $v_1 \dots v_5$ in $F[L]$ would give $v_1 v_3, v_3 v_5 \in R$ by (a), two $R$-edges at $v_3$. This excludes paths with at least 5 vertices and cycles of length at least 6, which contain such paths. A 4-cycle $v_1 v_2 v_3 v_4$ would give $v_1 v_3, v_2 v_4 \in R$, so its vertices would induce $K_4$ and $G = K_4$.

(c) $xy \in R$ by (a), and $r(z) \ne x, y$ because $R$ is a matching. The second $F$-neighbour of $x$ is not in $L$, since it would belong to the component.

(d) Apply (a) to $v_1 v_2 v_3$ and to $v_2 v_3 v_4$. The outer neighbour of $v_1$ is its $F$-neighbour other than $v_2$; it is not in $L$ because the component is maximal. The same holds for $v_4$. The vertices $v_1$ and $v_4$ are joined by an $F$-path of length 3, so they lie on opposite sides, and so do their $F$-neighbours.

(e) Otherwise $L = V(G)$ and $F[L] = F$ is connected with $n \ge 6$ vertices, contrary to (b). ∎

Lemma L3 (states of blocks).

(i) An isolated triangle $T$ has exactly one edge in $R$, say $xy$; call $z$ its apex. Then $zx, zy \in F$, $x, y \in L$, and the edges $x\,o(x)$ and $y\,o(y)$ are in $F$.

- If $z\,o(z) \in F$, the components of $F[L]$ containing $x$ and $y$ have at most two vertices, and $z \notin L$.
- If $z\,o(z) \in R$, we say $T$ is in P3-state. Then $\{x, z, y\}$ is a component of $F[L]$, and $o(x), o(y) \notin L$. The three outer neighbours lie on the side of $z$, every neighbour of $o(x)$ or of $o(y)$ lies on the other side, and $\{o(x), o(y), o(z)\}$ is independent. In particular a free triangle is never in P3-state.

(ii) A diamond with middle vertices $m_1, m_2$ and tips $t_1, t_2$ is either in state α, meaning $m_1 m_2 \in R$, or in state β, meaning its four vertices form a component of $F[L]$. In state α at most one tip is in $L$. If the tip $t_i$ is in $L$, then $\{m_1, t_i, m_2\}$ is a component of $F[L]$; otherwise $m_1$ and $m_2$ form two one-vertex components.

Proof. (i) A triangle has at least one edge in $R$ because $F$ is bipartite, and at most one because $R$ is a matching. The other statements about $x$ and $y$ follow since each vertex has at most one $R$-edge.

First case. Here $z \notin L$. The $F$-neighbours of $x$ are $z$ and $o(x)$. If $o(x) \in L$ had an $F$-neighbour $q \in L$ other than $x$, then (a) applied to $x\,o(x)\,q$ gives $xq \in R$, so $q = y$; then $x, y, o(x)$ is a triangle on the edge $xy$ and $T$ is not isolated. So the component of $x$ is $\{x\}$ or $\{x, o(x)\}$, and the same holds for $y$.

Second case. Now $x z y$ is a path in $F[L]$. If $o(x) \in L$, then (a) applied to $o(x)\,x\,z$ gives $o(x) z \in R$, so $o(x) = o(z)$ and $x, z, o(x)$ is a triangle on the edge $xz$, which is impossible. So $o(x), o(y) \notin L$ and $\{x, z, y\}$ is a component. The vertices $x, y$ lie on one side and $z$ on the other. The vertex $o(z)$ is on the side of $z$ because $z\,o(z) \in R$, and $o(x), o(y)$ are on the side of $z$ because their edges to $x, y$ are in $F$. All three edges at $o(x)$ are in $F$, so all neighbours of $o(x)$ lie on the other side, and the same holds for $o(y)$. Hence no two of the three outer neighbours are adjacent.

(ii) Each of the two triangles has exactly one $R$-edge. If $m_1 m_2 \notin R$, then $R$ contains one of $m_1 t_1, m_2 t_1$ and one of $m_1 t_2, m_2 t_2$, and these are disjoint. Say $m_1 t_1, m_2 t_2 \in R$. Then $t_1 m_2 m_1 t_2$ is a path in $F[L]$, a component by L2(b). In state α the tips lie opposite to $m_1, m_2$ and all four edges $m_i t_j$ are in $F$. If both tips were in $L$, the only edges leaving the diamond would be the two $R$-edges $t_1 s_1$ and $t_2 s_2$, and switching the diamond would gain 2. If $t_1 \in L$, its $F$-neighbours are $m_1, m_2$, whose $F$-neighbours are $t_1$ and $t_2 \notin L$. ∎

Lemma L4 (diamond conversion). Suppose a diamond is in state α and its tip $t_1$ is in $L$. Switching $\{t_1, m_1\}$ gives a maximum cut in which the diamond is in state β. The set $L$ loses $s_1 = r(t_1)$ and gains $t_2$, and the number of 3-vertex components of $F[L]$ strictly decreases.

Proof. The edges leaving $\{t_1, m_1\}$ are $m_1 m_2$ and $t_1 s_1$ in $R$, and $m_1 t_2$ and $t_1 m_2$ in $F$. So the switch changes the cut size by $2 - 2 = 0$ and the new cut is maximum. Afterwards the $R$-edges inside the diamond are $m_1 t_2$ and $m_2 t_1$, so the diamond is in state β. The vertex $s_1$ loses its only $R$-edge and $t_2$ gains one; nothing else changes in $L$. Let $\Delta$ be the vertex set of the diamond. Every component of the new $F[L]$ other than $\Delta$ avoids $\Delta$, and all edges that changed status meet $\Delta$. So such a component is a component of the old $F[L \setminus (\Delta \cup \{s_1\})]$. It is therefore contained in $C \setminus \{s_1\}$ for some old component $C \ne \{m_1, t_1, m_2\}$. If it has three vertices, either it equals $C$, or $s_1 \in C$ and $\lvert C \rvert = 4$. The latter is impossible: every vertex of a 4-vertex component has its $R$-partner inside that component by L2(d), while $r(s_1) = t_1$. So no new 3-vertex component appears, and the old component $\{m_1, t_1, m_2\}$ disappears. ∎

Lemma L5 (rotation). Suppose the isolated triangle $T = xyz$ is in P3-state with apex $z$. Switching $\{x, z\}$ gives a maximum cut in which $T$ is in P3-state with apex $x$. The set $L$ loses $o(z)$ and gains $o(x)$.

Proof. The edges leaving $\{x, z\}$ are $xy$ and $z\,o(z)$ in $R$, and $x\,o(x)$ and $zy$ in $F$. So the change is 0. Afterwards the $R$-edges at $T$ are $zy$ and $x\,o(x)$: the apex is $x$ and its outer edge is in $R$. The vertex $o(z)$ loses its $R$-edge, $o(x)$ gains one (it had none by L3(i)), and $x, y, z$ keep one each. ∎

## 6. Proof of Theorem A

Step 1 (choice of the cut). Among all maximum cuts choose one with the fewest 3-vertex components of $F[L]$. By Lemma L4, no diamond is in state α with a tip in $L$.

Step 2 (rotations). Call an isolated triangle in P3-state rotatable if it is good, and let $T_1, \dots, T_k$ be the rotatable triangles. By L3(i) they are not free, so by the definition of good they are tame and at distance at least 4 from every other block that is not a free triangle. In particular they are pairwise at distance at least 4. For each $T_j$ choose two vertices $a_j, c_j$ whose outer neighbours $u_j = o(a_j)$ and $v_j = o(c_j)$ have no common neighbour, and let $b_j$ be the third vertex. If $b_j$ is not the apex, apply Lemma L5 to make $b_j$ the apex.

These switches do not interfere with each other or with other blocks. The switch for $T_j$ changes the status of four edges only, each with both ends in $N[T_j]$. An edge at a vertex of another block $Q$ that is not a free triangle has both ends in $N[Q]$. Since the distance from $T_j$ to $Q$ is at least 4, no edge has both ends in $N[T_j]$ and also meets $Q$. So the set of $R$-edges at the vertices of $Q$ does not change. This set determines the state of $Q$, and for a diamond also which tips lie in $L$.

After step 2 the cut is still maximum, and:

- every $T_j$ is in P3-state with apex $b_j$;
- no diamond is in state α with a tip in $L$;
- every other isolated triangle that is not free has the state it had after step 1, and free triangles are never in P3-state (L3(i)).

Step 3 (merges). Put $H_0 = F$. For $j = 1, \dots, k$ let $H_j$ be obtained from $H_ {j-1}$ by deleting $a_j, b_j, c_j$ and identifying $u_j$ and $v_j$ into a new vertex $m_j$. Let $\hat F = H_k$.

Claim: in $H_ {j-1}$ the path $u_j a_j b_j c_j v_j$ satisfies the hypotheses of Lemma LC. Moreover $u_j$ and $v_j$ have degree 3 and no common neighbour. So $m_j$ has degree 4 in $H_j$, and all other degrees are unchanged.

In $F$ this holds by L3(i). The $R$-edge of $T_j$ is $a_j c_j$. So $a_j$ has the $F$-neighbours $b_j$ and $u_j$. Likewise $c_j$ has $b_j$ and $v_j$, and $b_j$ has $a_j$ and $c_j$. The vertices $u_j, v_j \notin L$ have degree 3 in $F$ and are not adjacent. They have no common neighbour in $G$, hence none in $F$. An earlier merge $i < j$ deletes vertices of $T_i$ and identifies $u_i$ with $v_i$, all inside $N[T_i]$. Since the distance from $T_i$ to $T_j$ is at least 4, no vertex of $N[T_j]$ is adjacent to a vertex of $N[T_i]$. So the neighbourhoods of $a_j, b_j, c_j, u_j, v_j$ are unchanged by earlier merges. A common neighbour of $u_j$ and $v_j$ could only arise as some $m_i$, which would need $u_j$ or $v_j$ to be adjacent to $u_i$ or $v_i$. This proves the claim.

Every $H_j$ has minimum degree at least 2, so Lemma LC applies at each step, and

$$
\gamma_t(F) \le \gamma_t(\hat F) + 2k , \qquad \lvert V(\hat F) \rvert = n - 4k .
$$

Step 4 (hypotheses of HY). $\hat F$ is connected, because deleting the inner vertices of a path and identifying its ends preserves connectivity. Its minimum degree is at least 2. Its maximum degree is at least 3: if $k \ge 1$ then $m_1$ has degree 4, and if $k = 0$ then $\hat F = F$ and L2(e) applies. The small vertices of $\hat F$ are the vertices of $L$ outside $T_1, \dots, T_k$, and adjacency among them is as in $F$. So the components of the subgraph of $\hat F$ induced by its small vertices are exactly the components of $F[L]$ other than $\{a_j, b_j, c_j\}$.

Step 5 (penalties). We show that $\hat p_0 + \hat p_1 + \hat p_3 \le w$, where $\hat p_i$ counts the $i$-paths of $\hat F$.

- Components with 1 or 2 vertices are not $i$-paths. There is no component with 5 or more vertices (L2(b)), so $\hat p_1 = 0$.
- A component with 3 vertices is a triangle in P3-state (L2(c)). It is not a triangle of a diamond, since no diamond is in state α with a tip in $L$ (L3(ii)). So it is an isolated triangle in P3-state. It is not free (L3(i)) and not one of the merged $T_j$, so it is not good.
- A component with 4 vertices is a diamond in state β (L2(d)). Its ends are the tips. Their outer neighbours $s_1, s_2$ are large, and by L2(d) they lie on opposite sides; in particular they are distinct, and an edge between them would be a cut edge. They were not merged, because merged vertices lie in some $N[T_j]$ and the diamond is at distance at least 4 from $T_j$. So $s_1$ and $s_2$ are adjacent in $\hat F$ exactly when they are adjacent in $G$. Hence the component is a 0-path exactly when the diamond is not tame.

Different blocks give different components, so every $i$-path comes from its own block that is not good.

Step 6 (conclusion). By HY, $\gamma_t(\hat F) \le (n - 4k + w)/2$. By step 3, $\gamma_t(F) \le (n+w)/2$. By T0, $\iota_1(G) \le \lfloor (n+w)/4 \rfloor$. ∎

Remarks.

- The proof is constructive once a TDS of $\hat F$ of the size given by HY is at hand. The verification program builds the whole chain: the cut, the rotations, the merges, a minimum TDS of $\hat F$, its lift through Lemma LC, and the final isolating set.
- The rotations are needed: the merged vertex has degree 4 only if $u_j$ and $v_j$ have no common neighbour.
- The cases left open by Theorem A are the triangles that are not tame, triangles close to each other, and diamonds whose tips have adjacent outer neighbours. They give 3-paths and 0-paths of the Henning–Yeo bound that this argument cannot absorb.

## 7. Proof of Theorem B (the family)

Let $\pi$ be the map from $V(G)$ to $V(H)$ that sends each new triangle $x_a x_b x_c$ to $x$ and fixes every other vertex. Every edge of $G$ either lies inside a new triangle or maps to an edge of $H$. So a path of length $\ell$ in $G$ maps to a walk of length at most $\ell$ in $H$.

- Degrees and connectivity: every vertex keeps degree 3, and $\pi$ shows $G$ is connected. Two vertices of $X$ are at distance at least 4, so no neighbour of a vertex of $X$ is in $X$ and the replacements do not interact.
- Triangles: let $Q$ be a triangle of $G$ that is not one of the new triangles. If $Q$ contained two vertices of a new triangle, its third vertex would be adjacent to both of them. But each vertex of a new triangle has only one neighbour outside it, and these neighbours are distinct, so the third vertex would lie in the same new triangle and $Q$ would be that new triangle. So $Q$ has at most one vertex in each new triangle, and $\pi$ maps $Q$ onto a triangle of $H$, contrary to girth at least 5. The new triangles are pairwise disjoint, so there are no diamonds and the blocks are exactly the $\lvert X \rvert$ new triangles.
- Outer neighbours: the outer neighbours of the triangle replacing $x$ are the neighbours $a, b, c$ of $x$ in $H$, which are not in $X$.
- Not free: $a \sim b$ would give a triangle $x a b$ in $H$.
- Tame: a common neighbour $y$ of $a$ and $b$ in $G$ is not in a new triangle, since a vertex of a new triangle has only one neighbour outside it. So $y$ is a vertex of $H$ other than $x$ adjacent to $a$ and $b$, and $x a y b$ is a 4-cycle in $H$. So no two outer neighbours have a common neighbour.
- Distance: a path in $G$ between the triangles replacing $x$ and $x'$ maps to a walk in $H$ from $x$ to $x'$, so its length is at least 4.

So every block is a tame triangle at distance at least 4 from all other blocks, every block is good, and $w(G) = 0$. Theorem A gives $\iota_1(G) \le \lfloor n/4 \rfloor$.

Since $X \ne \emptyset$, $G$ has a triangle. A vertex of $H$ that is not in $X$ lies in no triangle of $G$, so its neighbourhood is independent and it is the centre of an induced claw. Such a vertex exists because the neighbours of a vertex of $X$ are not in $X$.

Induced 6-cycles. In case (i), let $x\,a\,p\,q\,b$ be a 5-cycle of $H$ through $x \in X$. The vertices $a, p, q, b$ are within distance 2 of $x$, so they are not in $X$. In $G$ the vertices $x_a, a, p, q, b, x_b$ form a 6-cycle. A chord would be an edge of $H$ among $a, p, q, b$ other than $ap$, $pq$, $qb$, which creates a cycle of length at most 4 in $H$, or an edge at $x_a$ or $x_b$, whose neighbours are known. In case (ii), a 6-cycle of $H$ in a graph of girth at least 5 is induced, since a chord would create a cycle of length at most 4. A 6-cycle avoiding $X$ uses only vertices of $H$ outside $X$, and adjacency among these is the same in $G$ as in $H$.

Infinitely many examples: $GP(k,2)$ has girth 5 for odd $k \ge 5$ and even $k \ge 10$, and the vertex $u_0$ lies on the 5-cycle $u_0 u_1 u_2 v_2 v_0$. The Petersen graph is $GP(5,2)$ and the dodecahedron is $GP(10,2)$. ∎

## 8. Proof of Proposition C

The graph $G'$ is cubic: $s_1$ and $s_2$ each lose one neighbour and gain one, and the new edge is not a loop or a multiple edge because $s_1 \ne s_2$ and $s_1 \not\sim s_2$. If $G - \Delta$ is disconnected (with $\Delta$ the diamond), its components contain $s_1$ and $s_2$ respectively, and the new edge joins them.

Let $S'$ be a $K_ {1,2}$-isolating set of $G'$. Define $S$ as follows.

- If $s_1, s_2$ are both in $S'$, or both outside $S'$, let $S = S' \cup \{m_1\}$.
- If only $s_1 \in S'$, let $S = S' \cup \{t_2\}$.
- If only $s_2 \in S'$, let $S = S' \cup \{t_1\}$.

Every vertex of $G'$ covered by $S'$ in $G'$ is covered by $S$ in $G$. The only edge of $G'$ missing from $G$ is $s_1 s_2$. It matters only when exactly one end is in $S'$, say $s_1$, and then $s_2$ is covered by $t_2$. All four vertices of the diamond are covered: $N[m_1]$ is the whole diamond, and in the other cases the added tip covers itself and both middle vertices, while the remaining tip is adjacent to the end $s_i$ in $S'$. So the uncovered vertices of $G$ form a subset of the uncovered vertices of $G'$. The edges of $G$ among them are edges of $G'$. Hence $G - N[S]$ has maximum degree at most 1 and $\lvert S \rvert = \lvert S' \rvert + 1$.

If $G$ were a smallest counterexample containing such a diamond, then $G'$ would be a smaller connected cubic graph. So $\iota_1(G') \le (n-4)/4$ and $\iota_1(G) \le n/4$, a contradiction. ∎

The diamonds in Proposition C are tame, and tame diamonds are already good in Theorem A. So Proposition C does not enlarge the class covered by Theorem A; it is a separate reduction for an eventual full proof.

## 9. Conjecture M

The following is a conjecture, not a theorem.

Conjecture M. Every connected cubic graph $G$ of order $n$ has a maximum cut whose cut subgraph $F$ satisfies $\gamma_t(F) \le n/2$.

By T0, Conjecture M implies the Yin–An–Wu conjecture. Theorem A proves the weaker bound $(n+w)/2$. Büyükçolak and Yetgin's argument proves Conjecture M for triangle-free graphs, where every maximum cut works.

Computational evidence (Part A4 of the program):

- every connected cubic graph with $n \le 18$ has a maximum cut with $\gamma_t(F) \le n/2$ (exact $\gamma_t$ on every maximum cut);
- not every maximum cut works. The first examples are two graphs of order 14 that have maximum cuts with $\gamma_t(F) = 8 > 7$. Their graph6 codes are `M?AAD?WcPgL?B_Og?` and `M?AACGob@QM?E_Og?`. The number of graphs with such a bad maximum cut is 2 for $n = 14$, 0 for $n = 16$ and 8 for $n = 18$ (column `badcut` of the output).

So a proof of Conjecture M has to choose the cut, as the proof of Theorem A does.

## 10. Computer checks

The program `verify_cubic_isolation.py` is self-contained apart from `numpy`, the `nauty-geng` generator, and (for Part C) `ortools` and `networkx`. Its output is in `output.txt` (orders up to 16, Parts B and C) and `output_n18.txt` (order 18). All checks passed.

Part A, for every connected cubic graph of order $n \le 18$ from `nauty-geng -c -d3 -D3`:

- A1. Lemma 0. The definitions of free, tame and good, and $w$. Exact $\iota_1$ by brute force, compared with $\lfloor (n+w)/4 \rfloor$ and with $\lfloor n/4 \rfloor$.
- A2. Lemmas L1–L5 on every maximum cut (all $2^{n-1}$ partitions are enumerated). For L4 and L5 the switch is carried out and the new cut is analysed.
- A3. The proof of Theorem A on every maximum cut that minimises the number of 3-vertex components: the rotations, the locality claim, the hypotheses of LC at each merge, the hypotheses of HY, the penalties computed from Henning and Yeo's definitions, $\hat p \le w$, exact $\gamma_t(\hat F)$ against the HY bound, the explicit LC lift to a TDS of $F$, exact $\gamma_t(F) \le (n+w)/2$, and the final isolating set.
- A4. Conjecture M.
- A5. Proposition C for every diamond whose tips have distinct, non-adjacent outer neighbours. It checks $\iota_1(G) \le \iota_1(G') + 1$ and the explicit lift of every minimum isolating set of $G'$.

| $n$ | graphs | with a triangle | maximum cuts | cuts in A3 | diamond reductions | covered by Theorem A | new class, covered |
|---|---|---|---|---|---|---|---|
| 6 | 2 | 1 | 4 | 4 | 0 | 1 / 1 | 0 / 0 |
| 8 | 5 | 3 | 11 | 11 | 2 | 3 / 3 | 1 / 1 |
| 10 | 19 | 13 | 43 | 41 | 3 | 9 / 13 | 6 / 9 |
| 12 | 85 | 63 | 251 | 208 | 18 | 62 / 63 | 45 / 45 |
| 14 | 509 | 399 | 1,591 | 1,294 | 104 | 297 / 399 | 256 / 344 |
| 16 | 4,060 | 3,268 | 13,879 | 11,313 | 761 | 3,236 / 3,268 | 2,971 / 2,996 |
| 18 | 41,301 | 33,496 | 152,459 | 126,245 | 6,907 | 23,526 / 33,496 | 22,274 / 31,614 |

The column "covered by Theorem A" counts the graphs with a triangle for which $\lfloor (n+w)/4 \rfloor = \lfloor n/4 \rfloor$. The column "new class, covered" counts the graphs with a triangle, an induced claw and an induced 6-cycle (to which no earlier theorem applies), and how many of them Theorem A covers. For these small orders the conjecture itself is also verified directly by the exact values of A1. The only graph of order 4 is $K_4$.

Part B checks Lemma LC on every graph $B$ with at most 7 vertices and every non-adjacent pair $u, v$. It forms $H = B$ plus a path $u a b c v$ and lifts every TDS of $H^\ast$: 10,678 cases and 338,881 lifts.

Part C checks the family of Theorem B with exact values from CP-SAT. The base graphs are Petersen, Heawood, dodecahedron, Pappus, Desargues, McGee, Tutte–Coxeter and $GP(k,2)$ for $k = 7, 9, 10, 11, 12, 13$. For each, $X$ is a single vertex and a greedy set of vertices pairwise at distance at least 4. The resulting orders are 12 to 40. It checks $w = 0$, tameness, triangle, induced claw and induced 6-cycle, the exact $\iota_1 \le \lfloor n/4 \rfloor$, and runs the proof of Theorem A on a maximum cut. The Petersen graph with one triangle ($n = 12$, $\iota_1 = 3$) attains the bound. The blow-ups of the Pappus graph with $\lvert X \rvert = 3$ and of the McGee and Tutte–Coxeter graphs have no induced 6-cycle; they show that a condition like (i) or (ii) in Theorem B is needed for the claim that no earlier theorem applies.

## Reproduce

```
python3 verify_cubic_isolation.py > output.txt                       # n <= 16, Parts B and C (about 2 minutes)
python3 verify_cubic_isolation.py --nmin 18 --nmax 18 --skip-lc --skip-family > output_n18.txt
```

Requirements: Python 3.10 or later, `numpy`, `nauty-geng` on the path (package nauty), and for Part C `ortools` and `networkx`. The exit status is 0 exactly when every check passes; the last line of each output file (`exit 0`) records it. Options: `--nmax`, `--nmin`, `--lcmax`, `--skip-lc`, `--skip-family`.

## Prior work

- Y. Yin, X. An, B. Wu, $K_ {1,2}$-isolation number of claw-free cubic graphs, Bull. Malays. Math. Sci. Soc. 47 (2024) 75, [doi:10.1007/s40840-024-01672-w](https://doi.org/10.1007/s40840-024-01672-w). States the conjecture and proves it for claw-free cubic graphs.
- Y. Büyükçolak, F. Yetgin, $K_ {1,2}$-isolation in triangle-free cubic graphs, [arXiv:2611.39474](https://arxiv.org/abs/2611.39474) (29 November 2026). Proves $\lfloor n/4 \rfloor$ for connected triangle-free cubic graphs by a maximum cut and the Lam–Wei bound; this note extends that method.
- K. Bartolo, P. Borg, D. Scicluna, Solution to a 3-path isolation problem for subcubic graphs, Discrete Math. 349 (2026) 114970, [arXiv:2501.00419](https://arxiv.org/abs/2501.00419).
- K. Bartolo, P. Borg, D. Scicluna, Solution to a problem on isolation of 3-vertex paths, Discrete Math. 349 (2026) 115312, [arXiv:2506.19149](https://arxiv.org/abs/2506.19149).
- G. Boyer, W. Goddard, Bounds on independent isolation in graphs, Discrete Appl. Math. 372 (2025) 143–149, [arXiv:2503.09795](https://arxiv.org/abs/2503.09795).
- G. Zhang, B. Wu, $K_ {1,2}$-isolation in graphs, Discrete Appl. Math. 304 (2021) 365–374.
- X. Wei, G. Zhang, B. Zhao, A note on the P3-isolation number of a graph, RAIRO Oper. Res. 58 (2024) 4607–4619.
- Y. Huang, G. Zhang, X. Jin, New results on the 1-isolation number of graphs without short cycles, Discrete Appl. Math. 379 (2026) 222–235, [arXiv:2308.00581](https://arxiv.org/abs/2308.00581).
- M. A. Henning, A. Yeo, A new upper bound on the total domination number of a graph, Electron. J. Combin. 14 (2007) R65, [doi:10.37236/983](https://doi.org/10.37236/983). Theorem 2 is the bound HY used here.
- P. C. B. Lam, B. Wei, On the total domination number of graphs, Util. Math. 72 (2007) 223–240.

Searches on 2 December 2026 (arXiv API searches of titles, abstracts and authors for isolation papers, web search, GitHub issue search) found no paper or project that treats the conjecture for cubic graphs with triangles after arXiv:2611.39474. The only related GitHub item we found is a preregistration of Problem 19 of Büyükçolak and Yetgin (vertex-criticality, triangle-free case): [the-omega-institute/trureturing issue 37348](https://github.com/the-omega-institute/trureturing/issues/37348) (1 December 2026). It does not concern triangles.

## Status

- Not peer reviewed.
- We found no earlier source for Theorem A, Theorem B, Proposition C or Conjecture M. Proposition C is an elementary reduction. We could not read the full text of the Yin–An–Wu paper, which may use similar reductions for claw-free cubic graphs.
- Conjecture M is a conjecture. Its support is computational: all connected cubic graphs with at most 18 vertices.
- Computer checks: exhaustive for connected cubic graphs with at most 18 vertices (Parts A1–A5), exhaustive for Lemma LC on base graphs with at most 7 vertices, and 23 members of the family with up to 40 vertices.
- Prepared with assistance from Claude (Anthropic). Claude wrote the verification program and checked the proofs line by line in a separate refereeing pass.
