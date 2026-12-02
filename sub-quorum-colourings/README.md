# Sub-quorum colourings of a graph and its complement

A short note on the Nordhaus–Gaddum problem for the sub-quorum colouring number, posed in

> H. Ma, R. Sahbi, W. Zhang, *Sub-quorum colorings of graphs*, [arXiv:2609.25128](https://arxiv.org/abs/2609.25128) (v4, 10 October 2026), Section 9.

## Priority

The upper bound asked for in Conjecture 9.2 of that paper,

$$
\psi(G) + \psi(\overline{G}) \le n + 2 ,
$$

was first proved by **Derek Blair**, with a Lean 4 formalisation, in
[derekblair/math-proofs pull request #54](https://github.com/derekblair/math-proofs/pull/54)
("Prove the complementary sub-quorum coloring bound", merged 25 November 2026; dossier `research/dossiers/sub-quorum-nordhaus/`).
The order of growth of the minimum of the sum was settled in the same repository in
[pull request #55](https://github.com/derekblair/math-proofs/pull/55)
(merged 25 November 2026, US Pacific time; dossier `research/dossiers/sub-quorum-minimum/`), which proves $\lfloor \log_2 n \rfloor + 1 \le m(n) \le 80 \lceil \log_2 n \rceil$, where $m(n)$ is the minimum of $\psi(G) + \psi(\overline{G})$ over graphs of order $n$.

This note gives a different, short proof of the $n+2$ bound (Theorem 1) and some further results:
the set of attained extremal pairs and the sharp product bound (Theorem 2),
a characterisation of the graphs attaining $n+2$ (Theorem 3),
the bound "sub-quorum number at most the largest induced forest" (Theorem 4),
and the explicit bound $m(n) \le 2\lceil 2\log_2(en) \rceil$ for the minimum of the sum (Theorem 5).
We found no earlier source for Theorems 2–5, but our search was limited (see [Prior work](#prior-work)).

## Definitions

All graphs are finite and simple, with vertex set $V$ and $n = \lvert V \rvert$.
$N_G(v)$ and $N_G[v] = N_G(v) \cup \lbrace v \rbrace$ are the open and closed neighbourhoods, $\overline{G}$ is the complement, and for $S \subseteq V$ we write $d_S(v) = \lvert N_G(v) \cap S \rvert$.
The corresponding quantity in $\overline{G}$ is written $\bar d_T(v)$.

**Definition** (Def. 2.2 of the paper). A *sub-quorum colouring* of $G$ is an onto partial map $f$ from $V$ to $\lbrace 1, \dots, k \rbrace$ such that, with $S$ the domain of $f$, every $v \in S$ satisfies

$$
2 \, \lvert \lbrace u \in N_G[v] \cap S : f(u) = f(v) \rbrace \rvert \ \ge\ \lvert N_G[v] \cap S \rvert .
$$

Uncoloured vertices are ignored, only coloured closed neighbours count, and ties are allowed.
The *sub-quorum colouring number* $\psi(G)$ (written $\psi_\mathrm{sq}(G)$ in the paper) is the largest possible $k$.
The sets $f^{-1}(i)$ are the *classes*.

Other notation: $\alpha(G)$ is the independence number, $\omega(G)$ the clique number, and $\beta_2(G)$ the dissociation number (the largest size of a set $S$ with $\Delta(G[S]) \le 1$).
$F(G)$ is the largest order of an induced forest.
The paper shows $\psi(G) \ge \beta_2(G) \ge \alpha(G)$: colour a set $S$ with $\Delta(G[S]) \le 1$ by distinct colours.

## The bound $n+2$

Fix a sub-quorum colouring $f$ of $G$ with domain $S$ and $k$ colours, and a sub-quorum colouring $g$ of $\overline{G}$ with domain $T$ and $l$ colours.
For $v \in S$ let $p(v)$ be the size of the $f$-class of $v$; for $v \in T$ let $q(v)$ be the size of its $g$-class.
Put $I = S \cap T$, $m = \lvert I \rvert$ and $h = \lfloor m/2 \rfloor$.

**Lemma 1.**

1. $k = \sum_ {v \in S} 1/p(v)$ and $l = \sum_ {v \in T} 1/q(v)$.
2. $2p(v) \ge d_S(v) + 1$ for $v \in S$, and $2q(v) \ge \bar d_T(v) + 1$ for $v \in T$. In particular a singleton class $\lbrace v \rbrace$ has $d_S(v) \le 1$.
3. $p(v) + q(v) \ge h + 1$ for every $v \in I$.

*Proof.*
(1) Each class $C$ contributes $\lvert C \rvert \cdot (1/\lvert C \rvert) = 1$.
(2) The class of $v$ has at least as many vertices as it has vertices in $N_G[v]$, and the definition says those are at least half of the $d_S(v)+1$ vertices of $N_G[v] \cap S$.
(3) Every vertex of $I$ other than $v$ is a neighbour of $v$ in exactly one of $G$ and $\overline{G}$, so $\lvert N_G[v] \cap I \rvert + \lvert N_ {\overline{G}}[v] \cap I \rvert = m + 1$.
By (2), $2p(v) + 2q(v) \ge d_S(v) + \bar d_T(v) + 2 \ge m + 1$, and $p(v)+q(v)$ is an integer, so $p(v) + q(v) \ge \lceil (m+1)/2 \rceil = h + 1$. ∎

**Theorem 1.** For any sub-quorum colourings $f$ of $G$ and $g$ of $\overline{G}$ as above, $k + l \le \lvert S \cup T \rvert + 2$.
Consequently $\psi(G) + \psi(\overline{G}) \le n + 2$ for every graph $G$ of order $n \ge 1$, which is Conjecture 9.2 of the paper.

*Proof.* By Lemma 1(1),

$$
k + l \;=\; \sum_ {v \in S \setminus T} \frac{1}{p(v)} \;+\; \sum_ {v \in T \setminus S} \frac{1}{q(v)} \;+\; \sum_ {v \in I} \Big( \frac{1}{p(v)} + \frac{1}{q(v)} \Big).
$$

Every term of the first two sums is at most $1$. If $m \le 1$, every vertex of $I$ contributes at most $2$, so $k + l \le \lvert S \cup T \rvert + m \le \lvert S \cup T \rvert + 1$.

Let $m \ge 2$, so $h \ge 1$. For $v \in I$ we claim $1/p(v) + 1/q(v) \le 1 + 1/h$: if $p(v), q(v) \ge 2$ the left side is at most $1$; if $p(v) = 1$ then $q(v) \ge h$ by Lemma 1(3), and symmetrically.
Hence $k + l \le \lvert S \cup T \rvert + m/h$.

* If $m$ is even, $m/h = 2$.
* If $m$ is odd and $m \ge 5$, then $m/h = 2 + 1/h \le 5/2$; since $k + l$ is an integer, $k + l \le \lvert S \cup T \rvert + 2$.
* If $m = 3$, then $m/h = 3$, and $k + l = \lvert S \cup T \rvert + 3$ would need equality in every term, that is $p \equiv 1$ on $S$ and $q \equiv 1$ on $T$. Then by Lemma 1(2) each $v \in I$ has at most one neighbour in $I$ in $G$ and at most one in $\overline{G}$, while it has two neighbours in $I$ altogether; so $G[I]$ would be a $1$-regular graph on $3$ vertices, which does not exist. As $k + l$ is an integer, $k + l \le \lvert S \cup T \rvert + 2$. ∎

The bound is attained by the empty graph: $\psi(\overline{K_n}) = n$ and $\psi(K_n) = 2$ for $n \ge 2$.

## Attained pairs and the product

**Theorem 2.** Let $n \ge 2$. The pairs $(\psi(G), \psi(\overline{G}))$ with $\psi(G) + \psi(\overline{G}) = n+2$ that occur among graphs of order $n$ are exactly the pairs $(j, n+2-j)$ with $2 \le j \le n$. Consequently

$$
\max_ {\lvert V(G) \rvert = n} \psi(G) \, \psi(\overline{G}) \;=\; \Big\lfloor \frac{(n+2)^2}{4} \Big\rfloor .
$$

*Proof.* Every graph $H$ with at least two vertices has $\psi(H) \ge 2$: give two vertices two different colours and leave the rest uncoloured (each coloured vertex then has at most one coloured neighbour, which is allowed). So in an extremal pair both entries lie in $[2, n]$.
Conversely, for $2 \le a \le n$ let $G$ be $K_a$ plus $b = n - a$ isolated vertices.
Colouring the $b$ isolated vertices and two vertices of the clique with $b+2$ distinct colours gives $\psi(G) \ge b + 2$, and the clique is an independent set of size $a$ in $\overline{G}$, so $\psi(\overline{G}) \ge a$.
The sum is at least $n+2$, so by Theorem 1 both are equalities, and $(\psi(G), \psi(\overline{G})) = (n + 2 - a, a)$ runs over all required pairs.
For the product, $xy \le \lfloor (x+y)^2/4 \rfloor \le \lfloor (n+2)^2/4 \rfloor$ for non-negative integers with $x + y \le n+2$, and the pair $(\lfloor (n+2)/2 \rfloor, \lceil (n+2)/2 \rceil)$ is attained. ∎

## When is the bound attained?

Call $S \subseteq V$ *2-independent* in a graph $H$ if $\Delta(H[S]) \le 1$, and a *pivot set* in $H$ if $H[S]$ contains an edge $cd$ with $d_S(c) \le 3$, $d_S(d) \le 3$, and every other vertex of $S$ has $d_S \le 1$.
Directly from the definition: $S$ is 2-independent if and only if colouring every vertex of $S$ with its own colour is a sub-quorum colouring of $H$; and $S$ is a pivot set if and only if, for some edge $cd$ of $H[S]$, colouring $\lbrace c, d \rbrace$ with one colour and every other vertex of $S$ with its own colour is a sub-quorum colouring of $H$.
(At $c$ the class contributes $2$ coloured closed neighbours, which suffices exactly when $d_S(c) \le 3$.)

**Theorem 3.** Let $G$ have order $n \ge 2$. Then $\psi(G) + \psi(\overline{G}) = n + 2$ if and only if there are $S, T \subseteq V$ with $S \cup T = V$ of one of the following types:

* **(D)** $\lvert S \cap T \rvert = 2$, $S$ is 2-independent in $G$ and $T$ is 2-independent in $\overline{G}$;
* **(P)** $\lvert S \cap T \rvert = 3$, and one of $S$, $T$ is 2-independent (in $G$, respectively $\overline{G}$) while the other is a pivot set;
* **(Q)** $\lvert S \cap T \rvert = 4$, $S$ is a pivot set in $G$ and $T$ is a pivot set in $\overline{G}$.

Equivalently: there are sub-quorum colourings of $G$ and $\overline{G}$ whose domains cover $V$, in which every class is a singleton except for at most one class of size $2$ in each colouring, and whose domains meet in exactly $2 + (\text{number of classes of size } 2)$ vertices.
Moreover, type (D) exists if and only if $\beta_2(G) + \beta_2(\overline{G}) = n + 2$, and in type (Q) the set $S \cap T$ induces a path $P_4$ in $G$ (and in $\overline{G}$).

All three types are needed (all checked by computer, see below):

* the double star $S_ {2,2}$ has $\psi = 5$ and $\psi(\overline{S_ {2,2}}) = 3$, but $\beta_2(S_ {2,2}) + \beta_2(\overline{S_ {2,2}}) = 7$, so it has no certificate of type (D) (it has types (P) and (Q));
* the graph with graph6 code `G?o}X{` ($n = 8$, $\psi = 5$ on both sides) has only type (Q);
* the graph with graph6 code `F?rF_` ($n = 7$, $\psi(G) = 5$, $\psi(\overline{G}) = 4$) has only type (P).

*Proof of "if".* Colour $S$ and $T$ as described above the theorem. The number of colours is $\lvert S \rvert + \lvert T \rvert - (\text{number of pairs}) = n + \lvert S \cap T \rvert - (\text{number of pairs}) = n + 2$, and Theorem 1 gives the reverse inequality.

*The supplements.* A type (D) certificate gives $\beta_2(G) + \beta_2(\overline{G}) \ge \lvert S \rvert + \lvert T \rvert = n + 2$, and $\beta_2 \le \psi$ with Theorem 1 gives equality. Conversely, if $S$, $T$ are 2-independent with $\lvert S \rvert + \lvert T \rvert = n+2$, Theorem 1 applied to the all-singleton colourings gives $\lvert S \rvert + \lvert T \rvert \le \lvert S \cup T \rvert + 2$, so $S \cup T = V$ and $\lvert S \cap T \rvert = 2$.
For type (Q), let $\lbrace c, d \rbrace$ and $\lbrace c', d' \rbrace$ be the two pairs and $I = S \cap T$, $m = 4$, $h = 2$. By Lemma 1(3), every $v \in I$ has $p(v) = 2$ or $q(v) = 2$, so $I = \lbrace c, d, c', d' \rbrace$ with $p = 2, q = 1$ on $c, d$ and $p = 1, q = 2$ on $c', d'$.
By Lemma 1(2), $c'$ and $d'$ each have at most one $G$-neighbour in $\lbrace c, d \rbrace$, while $c$ and $d$ each have at most one $\overline{G}$-neighbour, hence at least one $G$-neighbour, in $\lbrace c', d' \rbrace$.
So the $G$-edges between the two pairs form a perfect matching, and with $cd \in E(G)$, $c'd' \notin E(G)$ the graph $G[I]$ is a path $c' - c - d - d'$ (up to naming).

*Proof of "only if".* Let $f$, $g$ be colourings with $k + l = n + 2$, with notation as before Lemma 1.
Theorem 1 gives $S \cup T = V$.
Put $D_f = \lvert S \rvert - k = \sum_C (\lvert C \rvert - 1)$, summed over the $f$-classes, and define $D_g$ in the same way. Then $k + l = n + m - D_f - D_g$, so

$$
D_f + D_g = m - 2 .
$$

In particular $m \ge 2$. If $m \in \lbrace 2, 3 \rbrace$, or $m = 4$ and $D_f = D_g = 1$, then $f$ and $g$ themselves have the required form (a class $C$ of size $2$ is an edge, since otherwise splitting it would give $k + l = n + 3$, contradicting Theorem 1). The remaining cases are: $m \ge 4$ with $D_f = 0$ or $D_g = 0$ (Case A), and $m \ge 5$ with $D_f, D_g \ge 1$ (Case B).

**Case A.** Suppose $D_g = 0$ and $m \ge 4$ (the case $D_f = 0$ is symmetric).
All $g$-classes are singletons, so $T$ is 2-independent in $\overline{G}$; in particular every $v \in I$ has at most one non-neighbour in $I$ (in $G$), so $d_S(v) \ge m - 2$ and, by Lemma 1(2), $p(v) \ge r := \lceil (m-1)/2 \rceil$.
Let $c$ be the number of $f$-classes meeting $I$. They cover $I$, so

$$
m - 2 = D_f \;\ge\; \sum_ {A \text{ meets } I} (\lvert A \rvert - 1) \;\ge\; m - c ,
$$

hence $c \ge 2$; and each such class has at least $r$ vertices, so $c(r-1) \le m - 2$.

* Sub-case $m$ even. Then $r = m/2 \ge 2$ and $c \le 2$, so $c = 2$ and all inequalities above are equalities: the two classes have $m/2$ vertices each, they partition $I$, and all other $f$-classes are singletons. Each $x \in I$ has $d_S(x) \le 2p(x) - 1 = m - 1$. If some $x, y \in I$ are non-adjacent in $G$, then $y$ is the only non-neighbour of $x$ in $I$, so $x$ has $m-2$ neighbours in $I$ and at most one in $S \setminus I$; similarly for $y$. If $G[I]$ is complete, pick any $x, y \in I$; then $x$ and $y$ have no neighbours in $S \setminus I$.
* Sub-case $m$ odd, $c = 2$. Then $r = h \ge 2$, and as before the two classes partition $I$ and all other $f$-classes are singletons; their sizes are $h$ and $h + 1$. A vertex $x$ of the class of size $h$ has $d_S(x) \le 2h - 1 = m - 2$, while it has at least $m-2$ neighbours in $I$; so it has no neighbour in $S \setminus I$ and exactly one non-neighbour in $I$. Pick two vertices $x, y$ of this class.
* Sub-case $m$ odd, $c \ge 3$. Then $c(h - 1) \le 2h - 1$ forces $h = 2$, $m = 5$, $c = 3$, and the three classes are pairs. So $p = 2$ on $I$, and $m - 2 \le d_S(v) \le 3$ gives $d_S(v) = 3$ with all three neighbours in $I$, for every $v \in I$: a $3$-regular graph on $5$ vertices, which does not exist.

In the two possible sub-cases put $S' = (S \setminus I) \cup \lbrace x, y \rbrace$. Vertices of $S \setminus I$ are $f$-singletons and have $d_S \le 1$; $x$ and $y$ have at most one neighbour in $S'$ by the above. So $S'$ is 2-independent in $G$, $S' \cup T = V$ and $S' \cap T = \lbrace x, y \rbrace$: a certificate of type (D).

**Case B.** Suppose $D_f, D_g \ge 1$ and $m \ge 5$, so $h \ge 2$.
Let $I_1 = \lbrace v \in I : p(v) = 1 \rbrace$, $I_2 = \lbrace v \in I : q(v) = 1 \rbrace$ and $I_0 = I \setminus (I_1 \cup I_2)$. By Lemma 1(3), $q \ge h$ on $I_1$ and $p \ge h$ on $I_2$; as $h \ge 2$ the sets $I_1$, $I_2$ are disjoint.

*Fact.* $(\lvert I_1 \rvert - 1)(\lvert I_2 \rvert - 1) \le 1$. Indeed each $v \in I_1$ has at most one $G$-neighbour in $S \supseteq I_2$, and each $u \in I_2$ has at most one $\overline{G}$-neighbour in $T \supseteq I_1$; counting $G$-edges between $I_1$ and $I_2$ gives $\lvert I_2 \rvert (\lvert I_1 \rvert - 1) \le \lvert I_1 \rvert$, which rearranges to the Fact.

For $v \in V$ let $w(v) = [v \in S]/p(v) + [v \in T]/q(v)$, so $\sum_v w(v) = k + l = n + 2$. Off $I_1 \cup I_2$ we have $w \le 1$, while $w = 1 + 1/q$ on $I_1$ and $w = 1 + 1/p$ on $I_2$. Therefore

$$
\sum_ {v \in I_1} \frac{1}{q(v)} + \sum_ {v \in I_2} \frac{1}{p(v)} \;=\; 2 + \mathrm{Def}, \qquad \mathrm{Def} = \sum_ {v \notin I_1 \cup I_2} (1 - w(v)) \;\ge\; 0. \qquad (1)
$$

Let $\mathcal{B}$ be the set of $g$-classes meeting $I_1$ and $\mathcal{A}$ the set of $f$-classes meeting $I_2$; all have at least $h$ vertices. The left side of (1) equals $\sum_ {B \in \mathcal{B}} \lvert B \cap I_1 \rvert / \lvert B \rvert + \sum_ {A \in \mathcal{A}} \lvert A \cap I_2 \rvert / \lvert A \rvert \le \lvert \mathcal{A} \rvert + \lvert \mathcal{B} \rvert$, so $\lvert \mathcal{A} \rvert + \lvert \mathcal{B} \rvert \ge 2$. Each of these classes contributes at least $h - 1$ to $D_f + D_g = m - 2 \le 2h - 1$, so $\lvert \mathcal{A} \rvert + \lvert \mathcal{B} \rvert \le 3$, with $3$ only when $h = 2$.

**Sub-case B1.** Suppose $\lvert \mathcal{A} \rvert + \lvert \mathcal{B} \rvert = 2$. Then every ratio in (1) is $1$ and $\mathrm{Def} = 0$: each $B \in \mathcal{B}$ lies in $I_1$, each $A \in \mathcal{A}$ lies in $I_2$, $p = 1$ on $S \setminus T$, $q = 1$ on $T \setminus S$, and $p = q = 2$ on $I_0$. Every vertex of $I_1$ lies in a class of $\mathcal{B}$ and every vertex of $I_2$ in a class of $\mathcal{A}$, so $I_1 = \bigcup \mathcal{B}$ and $I_2 = \bigcup \mathcal{A}$.

* $\mathcal{B} = \lbrace B_1, B_2 \rbrace$, $\mathcal{A} = \emptyset$: then $I_2 = \emptyset$. Since $D_f \ge 1$ there is an $f$-class of size at least $2$; it avoids $S \setminus T$ and $I_1$, so it lies in $I_0$, and its vertices have $q = 2$, so they lie in a $g$-pair different from $B_1, B_2$. Hence $D_g \ge 2(h-1) + 1$ and $D_f + D_g \ge 2h > m - 2$, a contradiction. The case $\mathcal{A} = \lbrace A_1, A_2 \rbrace$, $\mathcal{B} = \emptyset$ is symmetric.
* $\mathcal{B} = \lbrace B \rbrace$, $\mathcal{A} = \lbrace A \rbrace$: then $I_1 = B$ and $I_2 = A$ both have at least $h \ge 2$ vertices, so the Fact gives $\lvert I_1 \rvert = \lvert I_2 \rvert = 2$, hence $h = 2$, $m = 5$ and $I_0 = \lbrace y \rbrace$ with $p(y) = 2$. The $f$-class of $y$ has two vertices and avoids $S \setminus T$ and $I_1$ (where $p = 1$), so its second vertex lies in $I_2 = A$; but $f$-classes are disjoint and $y \notin A$, so this is impossible.

**Sub-case B2.** Suppose $\lvert \mathcal{A} \rvert + \lvert \mathcal{B} \rvert = 3$. Then $h = 2$, $m = 5$, $D_f + D_g = 3$, so every class in $\mathcal{A} \cup \mathcal{B}$ is a pair and there are no other non-singleton classes. By the symmetry between $G$ and $\overline{G}$ we may assume $\mathcal{B} = \lbrace B_1, B_2 \rbrace$ and $\mathcal{A} = \lbrace A \rbrace$. Now (1) reads $\lvert I_1 \rvert + \lvert I_2 \rvert = 4 + 2\,\mathrm{Def}$, with $1 \le \lvert I_2 \rvert \le 2$ (as $I_2 \subseteq A$) and $\lvert I_1 \rvert + \lvert I_2 \rvert \le 5$.

* $\lvert I_2 \rvert = 2$: the Fact gives $\lvert I_1 \rvert \le 2$, so $\lvert I_1 \rvert = 2$ and $I_0 = \lbrace y \rbrace$. As $p(y) \ge 2$, $y$ lies in the only non-singleton $f$-class $A = I_2$, a contradiction.
* $\lvert I_2 \rvert = 1$, $\lvert I_1 \rvert = 4$: then $I = I_1 \cup I_2$. Write $I_2 = \lbrace z \rbrace$ and $A = \lbrace z, z' \rbrace$; $z' \notin I$ since $p(z') = 2$, so $z' \in S \setminus T$. As $q(z) = 1$, $z$ has at most one $\overline{G}$-neighbour in $T \supseteq I_1$, hence at least $3$ $G$-neighbours in $I_1$. Then $d_S(z) \ge 3$, and the condition at $z$ (with $p(z) = 2$) requires $z \sim z'$, giving $d_S(z) \ge 4 > 2p(z) - 1$, a contradiction.
* $\lvert I_2 \rvert = 1$, $\lvert I_1 \rvert = 3$: then $\mathrm{Def} = 0$, $I_0 = \lbrace y \rbrace$, $p = 1$ on $S \setminus T$, $q = 1$ on $T \setminus S$ and $p(y) = q(y) = 2$. So $y \in A$, say $A = \lbrace z, y \rbrace$ with $I_2 = \lbrace z \rbrace$. The four vertices of $B_1 \cup B_2$ have $q = 2$, so they lie in $I_1 \cup I_0$; thus $B_1 \cup B_2 = I_1 \cup \lbrace y \rbrace$, say $B_1 = \lbrace a, a' \rbrace$, $B_2 = \lbrace b, y \rbrace$, $I_1 = \lbrace a, a', b \rbrace$.
  * For $x \in \lbrace a, a', b \rbrace$: $d_S(x) \le 1$ and $\bar d_T(x) \le 3$, and $x$ has $4$ other vertices in $I$. So $x$ has exactly one $G$-neighbour in $I$, no other $G$-neighbour in $S$, and no $\overline{G}$-neighbour in $T \setminus I$.
  * For $z$: $d_S(z) \le 3$ and $\bar d_T(z) \le 1$, so $z$ has exactly three $G$-neighbours in $I$, no other neighbour in $S$, and exactly one $\overline{G}$-neighbour $e$ in $T$, with $e \in I$. As $d_S(z) = 3$, the condition at $z$ forces $z \sim y$, so $e \in \lbrace a, a', b \rbrace$.
  * The two vertices of $\lbrace a, a', b \rbrace \setminus \lbrace e \rbrace$ are adjacent to $z$, which is therefore their only $G$-neighbour in $I$. So $e$ is not adjacent to them, nor to $z$; its unique $G$-neighbour in $I$ is $y$.
  * If $e = b$: then $b \sim y$ in $G$, so $b$ and $y$ are not adjacent in $\overline{G}$, and the $g$-class $\lbrace b, y \rbrace$ contributes only $y$ itself to $N_ {\overline{G}}[y]$; the condition at $y$ then gives $\bar d_T(y) \le 1$. But $a$ and $a'$ are $\overline{G}$-neighbours of $y$ (their $G$-neighbour in $I$ is $z$), a contradiction. So $e \in \lbrace a, a' \rbrace$, say $e = a'$.
  * Put $T' = (T \setminus S) \cup \lbrace a, b, z \rbrace$. In $\overline{G}$: $a$ and $b$ are adjacent (neither is adjacent to the other in $G$), $a$ and $z$, $b$ and $z$ are not, $z$ has no $\overline{G}$-neighbour in $T'$ (its only one is $a'$), $a$ and $b$ have no $\overline{G}$-neighbour in $T \setminus I$, and vertices of $T \setminus S$ have $\bar d_T \le 1$. So $T'$ is 2-independent in $\overline{G}$.
  * Finally $S$ is a pivot set in $G$ (the colouring $f$ has the single pair $A = \lbrace z, y \rbrace$ and singletons otherwise), $S \cup T' = V$ and $S \cap T' = \lbrace a, b, z \rbrace$: a certificate of type (P).

All cases end in a certificate or a contradiction. ∎

## Sub-quorum number and induced forests

**Theorem 4.** For every graph $G$,

$$
\beta_2(G) \;\le\; \psi(G) \;\le\; \max_ {S \subseteq V} \sum_ {v \in S} \min\Big\lbrace 1, \frac{2}{d_S(v) + 1} \Big\rbrace \;\le\; F(G) \;\le\; 2\alpha(G).
$$

All four inequalities are equalities for $K_n$, $n \ge 2$ (every term is $2$).

*Proof.* The first inequality is from the paper. For the second, take an optimal colouring with domain $S$; by Lemma 1, $\psi(G) = \sum_ {v \in S} 1/p(v)$ and $1/p(v) \le \min \lbrace 1, 2/(d_S(v)+1) \rbrace$.
For the third, fix $S$, order $S$ uniformly at random, and let $X$ be the set of $v \in S$ with at most one neighbour in $S$ earlier in the order. Vertex $v$ is in $X$ exactly when it is first or second among itself and its $d_S(v)$ neighbours in $S$, which has probability $\min \lbrace 1, 2/(d_S(v)+1) \rbrace$. $G[X]$ has no cycle: the last vertex of a cycle in $X$ would have two earlier neighbours in $S$. So some ordering gives an induced forest with at least the expected number of vertices.
For the last, a forest is bipartite, so one of its colour classes is an independent set with at least half of its vertices. ∎

## The minimum of the sum

Let $m(n) = \min \lbrace \psi(G) + \psi(\overline{G}) : \lvert V(G) \rvert = n \rbrace$.

**Theorem 5.** For every $n \ge 2$,

$$
\lfloor \log_2 n \rfloor + 1 \;\le\; m(n) \;\le\; 2 \lceil 2 \log_2(en) \rceil \;<\; 4 \log_2 n + 8 .
$$

Moreover $\min (\alpha + \omega) \le m(n) \le \min (F(G) + F(\overline{G})) \le 2 \min(\alpha + \omega)$, the minima being over graphs of order $n$.

The lower bound is Theorem 9.1 of the paper. The upper bound improves the constant $80$ of pull request #55; it is below the trivial value $n + 2$ from $n = 23$ on.

*Proof.* The chain: $\psi(G) \ge \alpha(G)$ and $\psi(\overline{G}) \ge \alpha(\overline{G}) = \omega(G)$ give the first inequality; Theorem 4 gives the second and, with $F(G) \le 2\alpha(G)$ and $F(\overline{G}) \le 2\omega(G)$, the third.

For the upper bound let $s = \lceil 2 \log_2(en) \rceil + 1$. Then $s \ge 6$ and $en \le 2^{(s-1)/2}$. If $s > n$, then $F(G) \le n \le s - 1$ for every $G$. Otherwise take $G$ uniformly at random on vertex set $\lbrace 1, \dots, n \rbrace$. A fixed $s$-set induces a fixed labelled graph with probability $2^{-s(s-1)/2}$, and there are at most $(s+1)^{s-1}$ labelled forests on $s$ vertices (each forest can be rooted, and by Cayley's formula there are $(s+1)^{s-1}$ rooted labelled forests on $s$ vertices). So the probability that $G$ or $\overline{G}$ has an induced forest on some $s$-set is at most

$$
2 \binom{n}{s} (s+1)^{s-1} \, 2^{-s(s-1)/2}
\;\le\; 2 \Big( \frac{en}{s} \Big)^{s} (s+1)^{s-1} \, 2^{-s(s-1)/2}
\;=\; \frac{2}{s+1} \Big( 1 + \frac{1}{s} \Big)^{s} \Big( en \cdot 2^{-(s-1)/2} \Big)^{s}
\;\le\; \frac{2e}{s+1} \;<\; 1 ,
$$

using $\binom{n}{s} \le (en/s)^s$, $(1 + 1/s)^s \le e$, $en \cdot 2^{-(s-1)/2} \le 1$ and $s \ge 6$.
Hence some $G$ has $F(G) \le s - 1$ and $F(\overline{G}) \le s - 1$, and Theorem 4 gives $\psi(G) + \psi(\overline{G}) \le 2(s - 1) = 2 \lceil 2 \log_2(en) \rceil$.
Finally $2 \lceil 2\log_2(en) \rceil < 4 \log_2 n + 4 \log_2 e + 2 < 4 \log_2 n + 8$. ∎

The leading constant of $m(n) / \log_2 n$ therefore lies in $[1, 4]$ asymptotically; by the chain above, $m(n)$ is within a factor $2$ of the Ramsey-type quantity $\min(\alpha + \omega)$.

## Exact small values

Computed exhaustively over all graphs of order $n$ up to isomorphism (`nauty-geng`), with $\psi$ computed exactly by two independent brute-force methods.
"Extremal" means $\psi(G) + \psi(\overline{G}) = n + 2$; each isomorphism class is counted once, so $G$ and $\overline{G}$ are counted separately when they are not isomorphic.
The columns D, P, Q count extremal graphs having a certificate of that type (a graph can have several types).

| $n$ | graphs | extremal | type D | type P | type Q | only P | only Q | $m(n)$ | max product |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 4 | 4 |
| 3 | 4 | 4 | 4 | 2 | 0 | 0 | 0 | 5 | 6 |
| 4 | 11 | 11 | 11 | 9 | 1 | 0 | 0 | 6 | 9 |
| 5 | 34 | 32 | 32 | 28 | 4 | 0 | 0 | 6 | 12 |
| 6 | 156 | 122 | 120 | 108 | 16 | 0 | 0 | 7 | 16 |
| 7 | 1044 | 538 | 512 | 458 | 60 | 16 | 0 | 7 | 20 |
| 8 | 12346 | 3036 | 2772 | 2418 | 262 | 198 | 2 | 7 | 25 |

Also $\min(\alpha + \omega) = 3, 4, 4, 4, 5, 5, 5$ and $\min(F(G) + F(\overline{G})) = 4, 5, 6, 7, 8, 9, 9$ for $n = 2, \dots, 8$.

## Reproduce

Requirements: a C compiler and `nauty-geng` (Debian/Ubuntu package `nauty`).

```sh
gcc -O2 -o verify_subquorum verify_subquorum.c -lm
nice -n 10 ./verify_subquorum 8 > results_n8.txt   # about 15 CPU seconds
```

`verify_subquorum.c` reads every graph of order $1, \dots, N$ from `nauty-geng -q N` and, for each graph $G$:

* computes $\psi(G)$ and $\psi(\overline{G})$ exactly by enumerating all partial set partitions of $V$ (method M1), and for $n \le 8$ also by a separate subset dynamic programme (method M2), and requires agreement, including the largest number of colours with each prescribed domain;
* checks Theorem 1 and its set-level form (for $n \le 8$, every pair of domains $S$, $T$);
* checks $\psi \ge 2$ for $n \ge 2$, $\beta_2 \le \psi$, and all inequalities of Theorem 4 (the fractional bound in exact integer arithmetic);
* searches for certificates of types D, P, Q and checks that they exist exactly for the extremal graphs, that type D exists exactly when $\beta_2(G) + \beta_2(\overline{G}) = n + 2$, that every type-Q certificate meets in an induced $P_4$, and that the structural description of 2-independent and pivot sets agrees with the colouring definition on every subset;
* checks Theorem 2 (the set of attained extremal pairs, the maximum product, and the family $K_a$ plus isolated vertices) and the bounds of Theorem 5 for small $n$;
* checks the first-moment inequality of Theorem 5 numerically for $2 \le n \le 10^6$, and reports the three example graphs.

The program prints `TOTAL FAILURES: 0` when every check passes. `results_n8.txt` is its output for $N = 8$.

## Prior work

* Ma, Sahbi, Zhang, [arXiv:2609.25128](https://arxiv.org/abs/2609.25128): definitions, $\psi \ge \beta_2$, $\psi(S_ {2,2}) = 5$, the lower bound of Theorem 5 (their Theorem 9.1), and Conjecture 9.2. Version 4 (10 October 2026) lists the conjecture as open.
* Derek Blair, [math-proofs PR #54](https://github.com/derekblair/math-proofs/pull/54), merged 25 November 2026: first proof of Conjecture 9.2, formalised in Lean 4 (`QuorumBounds.conjecture9_2`), by an incidence-graph argument on the two palettes; sharpness via the empty graph. The argument here is different.
* Derek Blair, [math-proofs PR #55](https://github.com/derekblair/math-proofs/pull/55), merged 25 November 2026 (US Pacific time): $\lfloor \log_2 n \rfloor + 1 \le m(n) \le 80 \lceil \log_2 n \rceil$, formalised in Lean 4 (`QuorumMinimum.minSum_order`), by a density-counting argument. Theorem 5 above improves the constant by a different (first-moment, induced-forest) argument.
* Quorum colourings (every vertex coloured) were introduced by S. M. Hedetniemi, S. T. Hedetniemi, R. Laskar and H. M. Mulder, *Quorum colorings of graphs*, AKCE Int. J. Graphs Comb. 10 (2013) 97–109, who asked for Nordhaus–Gaddum bounds for the quorum colouring number $\psi_q$. R. Sahbi and M. Chellali, *On some open problems concerning quorum colorings of graphs*, Discrete Appl. Math. 247 (2018) 294–299, [doi:10.1016/j.dam.2018.03.060](https://doi.org/10.1016/j.dam.2018.03.060), answered three of those problems, including a Nordhaus–Gaddum inequality; according to a search-engine summary of the publisher's abstract this is $\psi_q(G) + \psi_q(\overline{G}) \le n + 2$. We could not access the paper itself, so this is unconfirmed. Since $\psi_q \le \psi$, Theorem 1 contains that inequality, but not conversely; we make no claim about the quorum version.
* We did not find the statements of Theorems 2–5 in the paper, in Blair's two dossiers, in the repositories [the-omega-institute/subquorum-colorings](https://github.com/the-omega-institute/subquorum-colorings) and [the-omega-institute/trureturing](https://github.com/the-omega-institute/trureturing), in R. Sahbi, Y. Belkina, A. Bennadji, [arXiv:2609.39619](https://arxiv.org/abs/2609.39619), or by web search. This is not a guarantee of novelty. The averaging argument in Theorem 4 is the standard one behind the bound of Alon, Kahn and Seymour on induced forests (*Large induced degenerate subgraphs*, Graphs Combin. 3 (1987) 203–211).

## Status

* Not peer reviewed. The proofs are written proofs; none of the results here is formalised (only Blair's proofs of the $n+2$ bound and of the logarithmic order are).
* Checked by computer: every statement of Theorems 1–4, and the part of Theorem 5 for small $n$, on all graphs of order at most $8$ (12,346 graphs at $n = 8$), with exact arithmetic; and the first-moment inequality of Theorem 5 numerically for $n \le 10^6$ (it is proved for all $n$ above).
* An earlier, separate program (not included here) gave the same counts for $n \le 8$ and, for $n = 9$, $m(9) = 8$ and 21,354 extremal graphs among 274,668, with Theorem 3 holding; that $n = 9$ run has not been repeated with `verify_subquorum.c`.
* Open: the leading constant of $m(n) / \log_2 n$ (between $1$ and $4$); the minimum of the product $\psi(G)\,\psi(\overline{G})$.
* This note and the verification program were prepared with assistance from Claude (Anthropic). The proofs were checked line by line, and the statements were re-verified with an independently written program.
