# Randić index versus radius: maximum degree 6, subcubic blocks, at most n + 5 edges

The conjectures of Fajtlowicz (1988) and of Caporossi and Hansen (2000), which bound the Randić index of a connected graph from below by its radius, remain open in general. This note does not settle them. It proves both of them, the Caporossi–Hansen conjecture in its strong form, for a larger class of graphs than was covered before. The class contains every connected graph of maximum degree at most 6, every connected graph all of whose blocks have maximum degree at most 3, and every connected graph with at most $n+5$ edges, where $n$ is the number of vertices.

The method is that of Cygan, Pilipczuk and Škrekovski [CPS], who proved the case of maximum degree at most 4. Their proof reduces the problem to an inequality for special graphs that they call bags, and they prove that inequality for maximum degree at most 4. The new ingredient here is a proof of the bag inequality for maximum degree at most 6, and for maximum degree at most 8 when the core has cyclomatic number at most 6. The proof uses criticality inequalities, a discharging argument and a spanning-tree leaf bound. A reader who has [CPS] at hand can check every step; the results of [CPS] that are used are listed by number in Section 3.

Status: not peer reviewed. See Section 13.

Contents. 1. The conjectures and what is known. 2. Results. 3. Results quoted from the literature. 4. Proposition R: the reduction to bags. 5. Bags: identities and criticality. 6. Discharging. 7. The forest lemma. 8. Proof of Theorem 2. 9. Proof of Theorem 1. 10. Sharpness of Theorem 2. 11. Consequences and what remains. 12. Reproduce. 13. Status. 14. Prior work. References.

## 1. The conjectures and what is known

All graphs are finite and simple. For a graph $G$ with vertex degrees $d(v)$, the Randić index and the parameter of Dvořák, Lidický and Škrekovski [DLS] are

$$
R(G)=\sum_{uv\in E(G)}\frac{1}{\sqrt{d(u)\,d(v)}},\qquad R'(G)=\sum_{uv\in E(G)}\frac{1}{\max(d(u),d(v))}\le R(G).
$$

For a connected graph $G$:

- (F), Fajtlowicz [F]: $R(G)\ge\mathrm{rad}(G)-1$.
- (CH), Caporossi and Hansen [CH]: $R(G)\ge\mathrm{rad}(G)+\sqrt2-\tfrac32$.
- (CH+), the strong form, also from [CH]: $R(G)\ge\mathrm{rad}(G)$ unless $G$ is a path with an even number $n\ge4$ of vertices. For such a path, $R=\mathrm{rad}+\sqrt2-\tfrac32$.

(CH+) implies (CH), and (CH) implies (F). All three are open in general.

| Statement | Class of connected graphs | Source |
| --- | --- | --- |
| (CH+) | trees | [CH], as stated in [LG, Theorem A] |
| (F) | unicyclic; bicyclic; maximum degree at most 4 with cyclomatic number at most 5 | [LG] |
| (F) | biregular; tricyclic; at most 10 vertices | [YoL] |
| (F) | tetracyclic | You and Liu, as reported in [LG, note added in proof] |
| $R'\ge\mathrm{diam}/2$, hence $R\ge\mathrm{rad}/2$ | all | [DLS] |
| $R\ge\mathrm{diam}/2+\sqrt2-1$ | all with at least 3 vertices | [YL] |
| $R'\ge\mathrm{rad}-\tfrac12$, and (CH+) | maximum degree at most 4 | [CPS] |
| harmonic index at least the radius, hence (CH+) | unicyclic | [DTZ] |
| $R\ge\mathrm{rad}-\tfrac{31}{105}(k-1)$, hence (F) for $k\le4$ | cyclomatic number $k\ge1$ | [DTZ] |
| (F) | some infinite families with cyclomatic number above 4 | [DHAH] (abstract only seen) |
| (CH+) | cacti | [D1], [D2] |
| $R'\ge\mathrm{rad}-\tfrac12$, and (CH+) | $s(G)\le6$ (Section 2), or at most $n+5$ edges | this note |

The cactus result of Doig [D2] uses the same first step as Section 9 below. Doig deletes branches at cut vertices until every cut vertex lies in two blocks, and for a cactus this produces a graph of maximum degree at most 4, to which [CPS] applies.

## 2. Results

Notation. Write $\deg^{B}(v)$ for the degree of $v$ inside a block $B$. For a vertex $v$ of a connected graph $G$ with at least 2 vertices, let $s(v)$ be the sum of the two largest numbers $\deg^{B}(v)$ over the blocks $B$ that contain $v$. If $v$ lies in only one block, $s(v)=d(v)$. Let $s(G)$ be the largest $s(v)$.

Then $s(G)\le\Delta(G)$, the maximum degree. Moreover $s(G)\le2$ for trees and $s(G)\le4$ for cacti. If every block of $G$ has maximum degree at most 3, then $s(G)\le6$, whatever the degrees of the cut vertices.

The cyclomatic number of $G$ is $\lvert E\rvert-\lvert V\rvert+\kappa$, where $\kappa$ is the number of components. It is $m-n+1$ for a connected graph with $n$ vertices and $m$ edges, so "at most $n+5$ edges" means "cyclomatic number at most 6".

**Theorem 1.** Let $G$ be a connected graph with $n\ge2$ vertices such that (a) $s(G)\le6$, or (b) $G$ has at most $n+5$ edges. Then

- (i) $R'(G)\ge\mathrm{rad}(G)-\tfrac12$, and so $R(G)\ge\mathrm{rad}(G)-\tfrac12$;
- (ii) $R(G)\ge\mathrm{rad}(G)$, unless $G$ is a path with an even number $n\ge4$ of vertices.

So (F), (CH) and (CH+) hold for graphs of maximum degree at most 6, for graphs all of whose blocks have maximum degree at most 3, and for graphs with cyclomatic number at most 6.

Both inequalities can be equalities. Among the connected graphs with 4, 5, 6, 7, 8, 9 and 10 vertices, exactly 1, 1, 2, 4, 9, 17 and 38 have $R'=\mathrm{rad}-\tfrac12$; the smallest is the path on 4 vertices. Among all connected graphs with at most 10 vertices that are not even paths, $R=\mathrm{rad}$ holds only for $K_ {2}$ and the cycles on 4, 6, 8 and 10 vertices.

Bags [CPS, Definition 4.1]. A connected graph $H$ is a bag if

1. deleting all vertices of degree 1 leaves a connected graph $C=C(H)$ with at least 3 vertices and without bridges (the core);
2. every vertex has at most one neighbour of degree 1;
3. deleting any edge of $C$ increases $R'$, that is, $R'(H-e)>R'(H)$ for every $e\in E(C)$.

The vertices of degree 1 are the pendant vertices. Write $c=\lvert V(C)\rvert$, and $k(v)$ for the degree of $v$ in $C$. A core vertex of degree 5 (in $H$) is bad if it has no pendant neighbour, exactly two neighbours of degree 3 and three neighbours of larger degree. When $\Delta(H)\le6$ these three neighbours have degree 6. Let $\beta(H)$ be the number of bad vertices.

**Theorem 2.** Let $H$ be a bag with core $C$.

- (i) If $\Delta(H)\le5$, then $R'(H)\ge c/2$.
- (ii) If $\Delta(H)\le6$, then $R'(H)\ge c/2-\beta(H)/60$ and $R'(H)\ge\mathrm{rad}(C)+1$.
- (iii) If $\Delta(H)\le8$ and $C$ has cyclomatic number at most 6, then $R'(H)\ge\mathrm{rad}(C)+1$.

The cyclomatic number of $C$ is at most 6 exactly when the sum of $k(v)-2$ over the core vertices is at most 10, since that sum is $2\lvert E(C)\rvert-2c$.

The bound $c/2-\beta/60$ in (ii) is attained, with $\beta$ unbounded (Section 10). So $R'(H)\ge c/2$, the inequality at the heart of the proof of [CPS, Proposition 4.3], fails at maximum degree 6. The smallest bags with maximum degree at most 6 and $R'(H)<c/2$ have 9 core vertices.

**Proposition R.** Let $\mathcal{G}$ be a class of graphs that is closed under deleting vertices and edges. If $R'(H)\ge\mathrm{rad}(C(H))+1$ for every bag $H$ in $\mathcal{G}$, then $R'(G)\ge\mathrm{rad}(G)-\tfrac12$ for every connected graph $G$ in $\mathcal{G}$.

[CPS] do not state Proposition R; it is their proof of [CPS, Theorem 1.2] with "chemical" replaced by "in $\mathcal{G}$". They remark that the degree bound is used in only one step. Section 4 checks this claim step by step.

Theorem 1(i) follows from Proposition R and Theorem 2(ii), (iii), applied to the classes $\mathcal{G}_ {6}$ of graphs with maximum degree at most 6, and $\mathcal{G}_ {8}$ of graphs with maximum degree at most 8 and cyclomatic number at most 6. Both classes are closed under deleting vertices and edges.

## 3. Results quoted from the literature

From [CPS] (MATCH Commun. Math. Comput. Chem. 67 (2012) 451–466). Apart from Proposition 4.3, none of these uses a degree bound.

- [CPS, Lemma 2.1] For connected $G$: $\mathrm{rad}(G)\le\lvert V\rvert/2$. If $G$ has a vertex of degree $k\ge3$, then $\mathrm{rad}(G)\le(\lvert V\rvert-(k-2))/2$.
- [CPS, Lemma 2.2] (from [DLS]) Deleting an edge at a locally minimal vertex does not increase $R'$. A vertex is locally minimal if no neighbour has smaller degree.
- [CPS, Lemma 2.4] If $H$ is connected and $H-v$ has $k\ge3$ components, then one of them can be deleted so that the result is connected and has the same radius. The proof takes a component whose farthest vertex from $v$ is closest to $v$.
- [CPS, Lemma 2.5] If $K$ is a component of $H-v$, then $R'(H-V(K))\le R'(H)$.
- [CPS, Lemmas 3.1, 3.2, Theorem 3.3] The structure of a minimal counterexample (Section 4).
- [CPS, Definition 4.1] Bags (Section 2).
- [CPS, Lemma 4.2] In a bag: no core vertex is locally minimal; there are no vertices of degree 2; every core vertex of degree 3 has exactly one pendant neighbour; no two core vertices of degree 3 are adjacent.
- [CPS, Proposition 4.3] Every bag with maximum degree at most 4 satisfies $R'(H)\ge\mathrm{rad}(C(H))+1$. (Used in Theorem 2(ii) only for bags whose core has maximum degree at most 3.)
- [CPS, Lemma 5.1] and the computation at the end of [CPS, Section 5] (Section 4, steps 5 and 6).

From elsewhere.

- [BE] Bollobás and Erdős: a graph with $n$ vertices and no isolated vertex has $R\ge\sqrt{n-1}$.
- [YL] Yang and Lu: a connected graph with $n\ge3$ vertices has $R\ge\mathrm{diam}/2+\sqrt2-1$. (Only in Section 11.)

Two elementary facts, with proofs.

**[Cut]** Let $G$ be the union of two graphs $G_ {A}$ and $G_ {B}$ that share exactly one vertex $a$. Let $\alpha\ge1$ be the degree of $a$ in $G_ {A}$, and $\beta\ge1$ its degree in $G_ {B}$. Then

$$
R(G)\ge R(G_A)+R(G_B)+\sqrt{\alpha+\beta}-\sqrt\alpha-\sqrt\beta\ \ge\ R(G_A)+\sqrt{\alpha+\beta}-\sqrt\alpha .
$$

Proof. Only the edges at $a$ change weight. In $G_ {A}$ the edges at $a$ have total weight $S_ {A}\le\sqrt\alpha$, because each has weight at most $1/\sqrt\alpha$. In $G$ the same edges have total weight $S_ {A}\sqrt{\alpha/(\alpha+\beta)}$. So they lose at most $\sqrt\alpha-\alpha/\sqrt{\alpha+\beta}$. The same holds for $B$. The total loss is at most $\sqrt\alpha+\sqrt\beta-\sqrt{\alpha+\beta}$. Finally $R(G_ {B})\ge\sqrt{\lvert V(G_ {B})\rvert-1}\ge\sqrt\beta$ by [BE]. ∎

This is the two-piece form of [D2, Lemma 6.4].

**[Id]** For a graph without isolated vertices and with maximum degree $\Delta$,

$$
n-2R=\sum_{uv\in E}\Big(\frac{1}{\sqrt{d(u)}}-\frac{1}{\sqrt{d(v)}}\Big)^2\le(\sqrt\Delta-1)\,(R-R').
$$

Proof. The identity holds because each vertex $v$ meets $d(v)$ edges, so the terms $1/d(u)+1/d(v)$ sum to $n$. For $1\le a\le b\le\Delta$,

$$
\Big(\frac{1}{\sqrt a}-\frac{1}{\sqrt b}\Big)^2=\Big(\sqrt{\frac ba}-1\Big)\Big(\frac{1}{\sqrt{ab}}-\frac1b\Big)\le(\sqrt\Delta-1)\Big(\frac{1}{\sqrt{ab}}-\frac1b\Big),
$$

and the last bracket is the weight of the edge in $R$ minus its weight in $R'$. ∎

This replaces inequality (6.1) of [CPS], which holds only for degrees at most 4.

## 4. Proposition R: the reduction to bags

Let $\mathcal{G}$ be as in Proposition R, and suppose the proposition fails. Take a connected counterexample $G_ {0}\in\mathcal{G}$ with $\lvert V\rvert+\lvert E\rvert$ minimal, so $R'(G_ {0})<\mathrm{rad}(G_ {0})-\tfrac12$. The steps below follow [CPS, Sections 3 and 5]. At each step we say where membership in $\mathcal{G}$ is used.

Step 1 [CPS, Lemma 3.1 and Theorem 3.3(4)]. Every edge $e$ that is not a bridge is critical: $R'(G_ {0}-e)>R'(G_ {0})$. Indeed $G_ {0}-e$ is connected and smaller, its radius is at least $\mathrm{rad}(G_ {0})$ since distances can only grow, and it is in $\mathcal{G}$ (closure under deleting an edge). If $R'(G_ {0}-e)\le R'(G_ {0})$, it would be a smaller counterexample.

Step 2 [CPS, Lemma 3.2]. Every cut vertex $v$ splits $G_ {0}$ into exactly two components. Otherwise [CPS, Lemma 2.4] gives a component $K$ of $G_ {0}-v$ such that $G_ {0}-V(K)$ is connected with the same radius, and [CPS, Lemma 2.5] gives $R'(G_ {0}-V(K))\le R'(G_ {0})$. Since $G_ {0}-V(K)$ is in $\mathcal{G}$ (closure under deleting vertices), it would be a smaller counterexample. Consequently every vertex is incident with at most two bridges.

Step 3 [CPS, Theorem 3.3]. Call the components of $G_ {0}$ minus its bridges that have at least two vertices the bridgeless components. They have at least 3 vertices, since the graph is simple. The bridges form paths. Each such path joins two different bridgeless components, or joins a bridgeless component to a leaf, or is all of $G_ {0}$. A vertex of a bridgeless component is incident with at most one bridge, since otherwise it would split $G_ {0}$ into three components.

Step 4 [CPS, Section 5, items (1)–(4)]. For a bridgeless component $B$, let $H_ {B}$ be the subgraph of $G_ {0}$ induced by $V(B)$ and the neighbours of $V(B)$. Then $H_ {B}$ is a bag with core $B$.

- (1) A vertex of $H_ {B}$ outside $B$ has exactly one neighbour in $H_ {B}$. Two neighbours would put a bridge on a cycle. So deleting the vertices of degree 1 from $H_ {B}$ leaves $B$, which is connected, bridgeless and has at least 3 vertices.
- (2) By Step 3, a vertex of $B$ has at most one pendant neighbour in $H_ {B}$.
- (3) Let $vw$ be an edge of $B$. The degrees of $v$ and $w$ are the same in $H_ {B}$ and in $G_ {0}$, because every neighbour of $V(B)$ is in $H_ {B}$. Deleting $vw$ removes the weight $1/\max(d(v),d(w))$ and changes the weight of every other edge $vx$ by $1/\max(d(v)-1,d(x))-1/\max(d(v),d(x))$, and similarly at $w$. This change is a non-increasing function of $d(x)$, and $d(x)$ is at most as large in $H_ {B}$ as in $G_ {0}$. So $R'(H_ {B}-vw)-R'(H_ {B})\ge R'(G_ {0}-vw)-R'(G_ {0})>0$ by Step 1.
- (4) $H_ {B}$ is an induced subgraph of $G_ {0}$, so $H_ {B}\in\mathcal{G}$ (closure under deleting vertices).

This is the only point where [CPS] use their degree bound: their item (4) says that the graphs $H_ {i}$ "are induced subgraphs of chemical graphs, so they are chemical as well", and they then apply [CPS, Proposition 4.3]. Here the hypothesis of Proposition R gives $R'(H_ {B})\ge r_ {B}+1$, where $r_ {B}=\mathrm{rad}(B)$.

Step 5 [CPS, Lemma 5.1]. Build a tree $T$ from $G_ {0}$, treating each bridgeless component $B$ as follows. Delete the vertices of $B$ that meet no bridge, and add a new vertex $v_ {B}$. Join $v_ {B}$ by a path of length $r_ {B}$ to each vertex of $B$ that meets a bridge. Attach two further paths of length $r_ {B}+1$ at $v_ {B}$. By Step 3, $T$ is a tree, and [CPS, Lemma 5.1] states $\mathrm{rad}(T)\ge\mathrm{rad}(G_ {0})$. The proof uses no property of the class. Two details of it are worth checking. First, a centre of $T$ never lies inside one of the two extra paths, except at $v_ {B}$: moving it to $v_ {B}$ lowers its eccentricity, because the other extra path is as long. Second, suppose a centre of $T$ lies on the path from $v_ {B}$ to a vertex $u$ of $B$. It is mapped to a vertex on a shortest path in $B$ from $u$ to a centre of $B$. Then every path in $T$ from the centre of $T$ maps to a walk in $G_ {0}$ that is not longer.

Step 6 [CPS, Section 5, end]. Let $P$ be a longest path in $T$ and $l$ its length, so $\mathrm{rad}(T)=\lceil l/2\rceil\le(l+1)/2$.

If $P$ contains no vertex $v_ {B}$, then $G_ {0}$ has no bridgeless component. Indeed, if there were one, $P$ would lie in a component of $T$ minus all vertices $v_ {B}$; such a component is a path that has an end next to some $v_ {B}$, so $P$ could be extended. Then $G_ {0}$ is a tree in which every vertex has degree at most 2 (Step 2), that is, a path with $l$ edges. For $l\ge2$ we get $R'(G_ {0})=l/2\ge\lceil l/2\rceil-\tfrac12$, and for $l\le1$ the claim is clear.

Otherwise $P$ passes through $v_ {B_ {1}},\dots,v_ {B_ {k}}$ with $k\ge1$, and

$$
l=\sum_{i=0}^{k}d_i+2\sum_{i=1}^{k}r_i ,
$$

where $r_ {i}=r_ {B_ {i}}$. Here, for $1\le i\le k-1$, the number $d_ {i}$ counts the bridges on $P$ between $v_ {B_ {i}}$ and $v_ {B_ {i+1}}$. The number $d_ {0}$ counts the bridges on $P$ before $v_ {B_ {1}}$, and $d_ {k}$ those after $v_ {B_ {k}}$. If $P$ begins on one of the extra paths, then $d_ {0}=1$ by convention, and likewise for $d_ {k}$. Delete everything except the bags $H_ {B_ {i}}$ and the bridges of $P$. This is a sequence of applications of [CPS, Lemma 2.5] at the pendant vertices of the bags, so the result $G'$ has $R'(G')\le R'(G_ {0})$. Comparing edge weights in $G'$ with those in the bags gives

$$
R'(G')\ge\frac{d_0-1}{2}+\sum_{i=1}^{k-1}\frac{d_i-2}{2}+\frac{d_k-1}{2}+\sum_{i=1}^{k}R'(H_{B_i}).
$$

The reasons are these. An inner edge of a bridge path joins vertices of degree at most 2 and has weight $\tfrac12$. An edge from a vertex $u$ of $B_ {i}$ to a vertex of degree 2 or 1 has weight $1/d(u)$ in $G'$ and in $H_ {B_ {i}}$. When $d_ {i}=1$, the bridge $uu'$ from $B_ {i}$ to $B_ {i+1}$ is counted in both bags, with weights $1/d(u)$ and $1/d(u')$. Its weight in $G'$ is $\min(1/d(u),1/d(u'))\ge1/d(u)+1/d(u')-\tfrac12$, since both degrees are at least 3.

With $R'(H_ {B_ {i}})\ge r_ {i}+1$ the right-hand side is at least $l/2$. So $R'(G_ {0})\ge l/2\ge\mathrm{rad}(T)-\tfrac12\ge\mathrm{rad}(G_ {0})-\tfrac12$, a contradiction. ∎

Where [CPS] use "chemical". Implicitly in Steps 1 and 2 ([CPS, Lemmas 3.1, 3.2, Theorem 3.3(4)]), where the smaller graphs must again be chemical; this needs closure under deleting edges and vertices. Explicitly in Step 4, item (4), together with [CPS, Proposition 4.3]. And in [CPS, Section 6], inequality (6.1), which is used only for the passage from $R'$ to $R$ in [CPS, Theorem 1.3] and is replaced here by [Id]. Lemmas 2.1–2.5, 4.2 and 5.1 of [CPS] hold for all graphs.

## 5. Bags: identities and criticality

Let $H$ be a bag with core $C$. For a core vertex $v$ let $p(v)\in\{0,1\}$ be the number of its pendant neighbours. Let $\ell(v)$, $e(v)$ and $h(v)$ be the numbers of neighbours of smaller, equal and larger degree; the pendant neighbour counts in $\ell(v)$. A $k$-vertex is a core vertex with $d(v)=k$. Put

$$
g(v)=\frac{\ell(v)-h(v)}{d(v)},\qquad \psi(v)=\frac{\ell(v)}{d(v)(d(v)-1)} .
$$

(B0) Assign each edge to its end of larger degree, and half to each end if the degrees are equal. Since $\ell+e+h=d$,

$$
R'(H)=\sum_{v\in V(C)}\frac{\ell(v)+e(v)/2}{d(v)}=\frac c2+\frac12\sum_{v\in V(C)}g(v).
$$

(B1) Let $vw$ be a core edge with $d(v)\le d(w)$. Deleting it removes the weight $1/d(w)$. Every other edge $vx$ with $d(x)<d(v)$ goes from weight $1/d(v)$ to $1/(d(v)-1)$, an increase of $1/(d(v)(d(v)-1))$. Edges $vx$ with $d(x)\ge d(v)$ keep their weight. The same holds at $w$. When $d(v)<d(w)$, the deleted edge is one of the $\ell(w)$ edges from $w$ to lower neighbours; this turns $-1/d(w)$ into $-1/(d(w)-1)$. Hence

$$
R'(H-vw)-R'(H)=\begin{cases}\psi(v)+\psi(w)-\dfrac{1}{d(w)-1}, & d(v)<d(w),\\[2mm] \psi(v)+\psi(w)-\dfrac{1}{d(v)}, & d(v)=d(w).\end{cases}
$$

So axiom 3 of a bag is equivalent to the following, for every core edge $vw$:

- (C1) if $d(v)<d(w)$: $\psi(v)+\psi(w)>1/(d(w)-1)$;
- (C2) if $d(v)=d(w)=d$: $\ell(v)+\ell(w)\ge d$.

(B2) Every core vertex has $\ell(v)\ge1$ and $d(v)\ge3$. This is [CPS, Lemma 4.2(1),(2)]. It also follows from (C1) and (C2). Suppose $\ell(v)=0$. Then $v$ has no pendant neighbour, and every neighbour $w$ is a core vertex with $d(w)\ge d(v)$. If $d(w)>d(v)$, (C1) would need $\ell(w)>d(w)$. If $d(w)=d(v)$, (C2) would need $\ell(w)=d(w)$, although $v$ is a neighbour of $w$ of the same degree.

Local facts.

- (L3) A 3-vertex has $p=1$, $\ell=1$, $h=2$, so $g=-\tfrac13$. Its lower neighbours have degree at most 2, so by (B2) only the pendant can be one, and two adjacent 3-vertices would violate (C2). This is [CPS, Lemma 4.2(3),(4)].
- (L3′) If $w$ has a 3-neighbour, (C1) reads $\tfrac16+\ell(w)/(d(w)(d(w)-1))>1/(d(w)-1)$, that is, $\ell(w)>d(w)-d(w)(d(w)-1)/6$. So $\ell(w)\ge3$ if $d(w)=4$, and $\ell(w)\ge2$ if $d(w)\in\{5,6\}$.
- (L4) A 4-vertex with $j$ neighbours of degree 3 has $\ell=p+j$. If $j\ge1$, then $\ell\ge3$ by (L3′). So either $p=1$ and $j\in\{2,3\}$, or $p=0$ and $j\in\{3,4\}$. If $j=0$, then $\ell=p=1$ by (B2).
- (L4′) If a 5-vertex $w$ has a 4-neighbour $v$ with $\ell(v)=1$, then (C1) reads $\tfrac1{12}+\ell(w)/20>\tfrac14$, so $\ell(w)\ge4$.

## 6. Discharging

Give every core vertex $v$ the charge $g(v)$, and process the core vertices in order of increasing degree (in any order within a degree). When $u$ is processed, it has already paid its lower core neighbours; let $x$ be its charge at that moment. If $x<0$ and $h(u)\ge1$, each higher neighbour of $u$ pays $\delta(u)=-x/h(u)$ to $u$. This amount is the demand of $u$. Otherwise $\delta(u)=0$.

The total charge is unchanged. Every vertex with a higher neighbour ends with a non-negative charge. A vertex $z$ with $h(z)=0$ (a local maximum) ends with $\ell(z)/d(z)$ minus the demands of its lower core neighbours. The demands are bounded as follows.

- (D3) A 3-vertex has demand $\tfrac16$: it starts with $-\tfrac13$ and has two higher neighbours.
- (D4) A 4-vertex with $j$ neighbours of degree 3 pays $j/6$ and is left with $(j+p-h)/4-j/6$. For $(j,p)$ equal to $(2,1)$, $(3,1)$, $(3,0)$ and $(4,0)$, the cases of (L4) with $j\ge1$, this is at least $\tfrac16$, $\tfrac12$, $0$ and $\tfrac13$. If $j=0$ it is $(1-h)/4$, negative only for $h\in\{2,3\}$, with demand $(h-1)/(4h)\in\{\tfrac18,\tfrac16\}$. So every demand of a 4-vertex is at most $\tfrac16$, and a 4-vertex with positive demand has $\ell=1$. A 4-vertex with $h=0$ ends with at least $\tfrac14$.
- (D5) A 5-vertex $w$ pays $\tfrac16$ to each 3-neighbour, which needs $\ell(w)\ge2$ by (L3′). It pays at most $\tfrac16$ to each 4-neighbour of positive demand, which needs $\ell(w)\ge4$ by (D4) and (L4′). By the value of $\ell=\ell(w)$:
  - $\ell=1$: it pays nothing, and its demand is $(h-1)/(5h)\le\tfrac{3}{20}$.
  - $\ell=2$: it pays $j/6\le\tfrac13$, where $j$ is its number of 3-neighbours, and its demand is $(j/6-(2-h)/5)/h$. This is at most $\tfrac16$, except when $j=2$ and $h=3$, where it is $\tfrac{8}{45}$. Then $p=e=0$, and $w$ is bad.
  - $\ell=3$: the demand is at most $(\tfrac12-(3-h)/5)/h\le\tfrac{3}{20}$.
  - $\ell=4$: then $h\le1$ and the demand is at most $\tfrac23-\tfrac35=\tfrac1{15}$.
  - $h=0$: it ends with at least $\ell/5-(\ell-p)/6\ge0$.
- (D6) A 6-vertex receives demands of at most $\tfrac{8}{45}$ each, and of at most $\tfrac16$ from neighbours that are not bad. If $h\ge1$, its demand is at most $(\ell(\tfrac{8}{45}-\tfrac16)+h/6)/h=\ell/(90h)+\tfrac16\le\tfrac29$. If $h=0$, it ends with at least $\ell/6-(\ell-p)/6-b/90\ge-b/90\ge-\tfrac1{15}$, where $b$ is its number of bad neighbours.
- (D7) A 7-vertex receives demands of at most $\tfrac29$ each. If $h\ge1$, its demand is at most $5\ell/(63h)+\tfrac17\le\tfrac{13}{21}$. If $h=0$, it ends with at least $\ell/7-2\ell/9=-5\ell/63\ge-\tfrac59$.
- (D8) An 8-vertex with $h=0$ and with $a_ {5}$, $a_ {6}$, $a_ {7}$ neighbours of degrees 5, 6, 7 ends with at least

$$
\frac{\ell}{8}-\frac{\ell-p}{6}-a_5\Big(\frac{8}{45}-\frac16\Big)-a_6\Big(\frac29-\frac16\Big)-a_7\Big(\frac{13}{21}-\frac16\Big)\ \ge\ -\frac{\ell}{24}-\frac{a_5}{90}-\frac{a_6}{18}-\frac{19\,a_7}{42}.
$$

Since the sum of $g(v)$ equals the sum of the final charges, and only local maxima can end negative:

- (S5) if $\Delta(H)\le5$, then the sum of $g(v)$ is at least 0;
- (S6) if $\Delta(H)\le6$, then the sum of $g(v)$ is at least $-\beta(H)/30$. Indeed, local maxima of degree 4 or 5 end non-negative; every 6-vertex is a local maximum and ends with at least $-b/90$; and each bad vertex has three neighbours of degree 6;
- (S7) if $\Delta(H)\le7$, then the sum of $g(v)$ is at least $-N^{0}(6)/15-5N(7)/9$. Here $N(7)$ is the number of 7-vertices, and $N^{0}(6)$ is the number of 6-vertices without a 7-neighbour.

The values $\tfrac16$, $\tfrac{8}{45}$, $\tfrac29$, $\tfrac{13}{21}$, $-\tfrac1{15}$ and $-\tfrac59$ are exactly the extreme values over all local configurations allowed by (C1). The program of Section 12 computes them by a dynamic programme over degrees, independently of the hand derivation.

## 7. The forest lemma

For a forest $F\subseteq E(C)$ let $\sigma(F)$ be the sum over the core vertices of $\max(0,\deg^{F}(v)-2)$.

**Lemma.** $\mathrm{rad}(C)\le(c-\sigma(F))/2$.

Proof. Extend $F$ to a spanning tree $T$ of $C$. A tree with at least two vertices has $2+\sum\max(0,\deg^{T}(v)-2)\ge2+\sigma(F)$ leaves. A path in $T$ contains at most two leaves, so it misses at least $\sigma(F)$ vertices, and $\mathrm{diam}(T)\le c-1-\sigma(F)$. Hence $\mathrm{rad}(C)\le\mathrm{rad}(T)=\lceil\mathrm{diam}(T)/2\rceil\le(c-\sigma(F))/2$. ∎

A star at a core vertex of core degree $k$ gives $\sigma=k-2$; this case is [CPS, Lemma 2.1]. By (B0) and the lemma, $R'(H)\ge\mathrm{rad}(C)+1$ follows as soon as

$$
(\star)\qquad \sum_{v\in V(C)}g(v)+\sigma(F)\ge2\quad\text{for some forest }F\subseteq E(C).
$$

## 8. Proof of Theorem 2

(i) By (B0) and (S5).

(ii) Let $\Delta(H)\le6$. The first inequality follows from (B0) and (S6). For the second we prove $(\star)$, in three cases.

- If $C$ has maximum degree at most 3, then $\Delta(H)\le4$ by axiom 2, and [CPS, Proposition 4.3] applies.
- If $\beta(H)=0$ and $C$ has a vertex of core degree at least 4, take $F$ to be the star of that vertex in $C$. Then $\sigma(F)\ge2$ and the sum of $g$ is at least 0 by (S6).
- If $\beta=\beta(H)\ge1$, choose a maximal set $W$ of bad vertices whose closed neighbourhoods in $C$ are pairwise disjoint, and let $F$ be the union of the stars in $C$ of the vertices of $W$. These stars are vertex-disjoint, so $F$ is a forest, and $\sigma(F)=3\lvert W\rvert$ because a bad vertex has core degree 5. A bad vertex $w$ meets the closed neighbourhood of at most 17 other bad vertices: two bad vertices are never adjacent (a bad vertex has no neighbour of degree 5), each of the two 3-neighbours of $w$ has one other core neighbour, and each of the three 6-neighbours has at most five others. So $\lvert W\rvert\ge\lceil\beta/18\rceil$. Then the sum of $g$ plus $\sigma(F)$ is at least $3\lceil\beta/18\rceil-\beta/30$. This is at least $3-\tfrac{18}{30}>2$ when $\beta\le18$, and at least $\beta/6-\beta/30=2\beta/15>2$ when $\beta>18$.

(iii) Let $\Delta(H)\le8$, and let the sum of $k(v)-2$ over the core be at most 10. Since $k(v)\ge d(v)-1$, writing $N(j)$ for the number of $j$-vertices,

$$
5N(8)+4N(7)+3N(6)+2N(5)+N(4)\le10 .
$$

- If $\Delta(H)\le6$, use (ii).
- If $\Delta(H)=7$, then $(N(7),N(6))$ is $(2,0)$ or $(1,t)$ with $t\le2$. By (S7) the sum of $g$ is at least $-\tfrac{10}{9}$. A 7-vertex has core degree at least 6, so its star has $\sigma\ge4$, and $(\star)$ holds.
- If $N(8)=2$, all other core vertices are 3-vertices. Each 8-vertex is a local maximum whose lower core neighbours are 3-vertices, so it ends with at least $-\ell/24\ge-\tfrac13$. The sum of $g$ is at least $-\tfrac23$, and the star of an 8-vertex has $\sigma\ge5$.
- If $N(8)=1$, let $z$ be the 8-vertex. Then $4N(7)+3N(6)+2N(5)+N(4)\le5$, so $N(7)\le1$, and $N(7)=1$ forces $N(6)=N(5)=0$. If there is a 7-vertex $y$ adjacent to $z$, then $y$ is not a local maximum and $z$ ends with at least $-\tfrac13-\tfrac{19}{42}$. If there is a 7-vertex not adjacent to $z$, it ends with at least $-\tfrac59$ and $z$ with at least $-\tfrac13$. If $N(7)=0$, then $N(6)\le1$ and $N(5)\le2$; a 6-vertex ends with at least $-\tfrac1{15}$ if it is a local maximum, and $z$ ends with at least $-\tfrac13-\tfrac1{18}-\tfrac2{90}$. In every case the sum of $g$ is at least $-\tfrac89$, and the star of $z$ has $\sigma\ge5$. ∎

## 9. Proof of Theorem 1

Reduction. While some cut vertex $v$ of $G$ has at least three components in $G-v$, delete one of them as in [CPS, Lemma 2.4]. Each step keeps the graph connected and keeps the radius. It does not increase $R'$, by [CPS, Lemma 2.5]. It strictly decreases $R$, by [Cut] with $\beta\ge1$. The result $G'$ is a connected subgraph of $G$ with

$$
\mathrm{rad}(G')=\mathrm{rad}(G),\qquad R'(G')\le R'(G),\qquad R(G')\le R(G),
$$

in which every vertex lies in at most two blocks, because the number of blocks at a vertex $v$ equals the number of components of $G'-v$.

Degrees in $G'$.

- In case (a), $\Delta(G')\le s(G)\le6$. Every block of $G'$ lies inside a block of $G$. The blocks of $G'$ at a vertex $v$ that lie inside the same block $B$ of $G$ together have at most $\deg^{B}(v)$ edges at $v$. Since $v$ lies in at most two blocks of $G'$, its degree in $G'$ is at most the sum of $\deg^{B}(v)$ over at most two blocks $B$ of $G$. That sum is at most $s(v)$.
- In case (b), $\Delta(G')\le8$ and $G'$ has cyclomatic number at most 6. A 2-connected block $B$ with cyclomatic number $k$ has maximum degree at most $k+1$, because $B-v$ is connected and so $\lvert E(B)\rvert-\deg^{B}(v)\ge\lvert V(B)\rvert-2$. A bridge has degree 1 at its ends, which is also $k+1$ with $k=0$. The cyclomatic numbers of the blocks of $G'$ add up to that of $G'$, which is at most that of $G$. So a vertex in at most two blocks has degree at most $6+2=8$.

(i) In case (a), $G'$ lies in the class $\mathcal{G}_ {6}$ of graphs with maximum degree at most 6. Every bag in $\mathcal{G}_ {6}$ satisfies the bag inequality by Theorem 2(ii). In case (b), $G'$ lies in the class $\mathcal{G}_ {8}$ of graphs with maximum degree at most 8 and cyclomatic number at most 6. A bag $H$ in $\mathcal{G}_ {8}$ has $\Delta(H)\le8$, and its core has the cyclomatic number of $H$, which is at most 6; so Theorem 2(iii) applies. Both classes are closed under deleting vertices and edges. Proposition R gives $R'(G')\ge\mathrm{rad}(G')-\tfrac12$, and so $R'(G)\ge R'(G')\ge\mathrm{rad}(G)-\tfrac12$.

(ii) First for $G'$, with $n'$ vertices; recall $\Delta(G')\le8$.

- If $\Delta(G')\le2$, then $G'$ is a path or a cycle. A cycle has $R=n'/2\ge\mathrm{rad}$. A path with $n'\ge3$ vertices has $R=(n'-3)/2+\sqrt2$ and radius $\lfloor n'/2\rfloor$, so $R\ge\mathrm{rad}$ unless $n'$ is even and at least 4, where $R=\mathrm{rad}+\sqrt2-\tfrac32$. For $n'=2$, $R=\mathrm{rad}=1$.
- Otherwise $\mathrm{rad}(G')\le(n'-1)/2$ by [CPS, Lemma 2.1]. If $n'-2R(G')\le1$, then $R(G')\ge(n'-1)/2\ge\mathrm{rad}$. If $n'-2R(G')>1$, then [Id] gives $R(G')-R'(G')>1/(\sqrt8-1)>\tfrac12$, so $R(G')>R'(G')+\tfrac12\ge\mathrm{rad}$ by (i).

So $R(G)\ge R(G')\ge\mathrm{rad}(G)$, unless $G'$ is a path with an even number $n'\ge4$ of vertices. In that case, if $G'\ne G$, consider the last deletion, made at a vertex $a$ of $G'$. Before it, $a$ had at least three components, and after it, $a$ still separates $G'$, so $a$ is an inner vertex of the path and has degree $\alpha=2$ in $G'$. By [Cut] the graph before the last deletion has $R\ge R(G')+\sqrt3-\sqrt2=\mathrm{rad}+\sqrt3-\tfrac32>\mathrm{rad}$, and the earlier deletions only decreased $R$. ∎

## 10. Sharpness of Theorem 2

The Z-W-X bags. Fix $z\ge3$. Take vertices $Z_ {0},\dots,Z_ {z-1}$, $W_ {0},\dots,W_ {2z-1}$ and $X_ {0},\dots,X_ {2z-1}$. Indices of $Z$ are taken modulo $z$, and those of $W$ and $X$ modulo $2z$. Join $W_ {i}$ to $Z_ {\lfloor i/2\rfloor}$, $Z_ {\lfloor i/2\rfloor+1}$ and $Z_ {\lfloor i/2\rfloor+2}$. Join $X_ {i}$ to $W_ {i}$ and $W_ {i+1}$. Give each $X_ {i}$ a pendant vertex.

Then each $Z$ has degree 6 with six neighbours of degree 5, each $W$ has degree 5 with two neighbours of degree 3 and three of degree 6, and each $X$ has degree 3. Every $W$ is bad, so $\beta=2z$ and $c=5z$. The criticality inequalities hold: for $XW$ edges, $\tfrac16+\tfrac{2}{20}>\tfrac14$; for $WZ$ edges, $\tfrac{2}{20}+\tfrac{6}{30}>\tfrac15$. The core is connected and bridgeless, since $W_ {2j}$ and $W_ {2j+1}$ have the same three neighbours among the $Z$. The sum of $g$ is $z\cdot1+2z\cdot(-\tfrac15)+2z\cdot(-\tfrac13)=-z/15$, so by (B0)

$$
R'(H)=\frac{5z}{2}-\frac{z}{30}=\frac c2-\frac{\beta(H)}{60}.
$$

This is equality in Theorem 2(ii), and $R'(H)-c/2=-z/30$ is unbounded below. (The second inequality of Theorem 2(ii) is far from tight here: $\mathrm{rad}(C)$ is about $z/2$.)

Small cases. Among all bags with at most 9 core vertices, those with maximum degree at most 6 satisfy $R'(H)\ge c/2$ when $c\le8$. For $c=9$ there are four labelled examples with $R'(H)<c/2$ (Section 12), all with equality $R'(H)=c/2-\beta/60$. One of them has 13 vertices and graph6 code `L?rFffrG?_@?@?`. It consists of:

- a triangle $xyz$;
- four vertices $a,a',b,b'$, each joined to all of $x,y,z$;
- two vertices $s,s'$, each joined to $a$ and $a'$;
- pendant vertices at $b$, $b'$, $s$ and $s'$.

Here $a$ and $a'$ are bad and $c=9$. Moreover $R'(H)=\tfrac{67}{15}=\tfrac92-\tfrac1{30}$.

Equality in the bag inequality. Among all bags with at most 9 core vertices, $R'(H)=\mathrm{rad}(C)+1$ holds only for the core $K_ {2,3}$ with a pendant vertex at each of its five vertices ($R'=3$, $\mathrm{rad}=2$).

## 11. Consequences and what remains

Consequences. Combine Theorem 1 with [BE], [YL] and the computer check of all connected graphs with at most 10 vertices (Section 12). A counterexample to (F) must have at least 11 vertices, at least $n+6$ edges and $s(G)\ge7$, hence a vertex of degree at least 7. It must have $n\le(\mathrm{rad}-1)^2$, by [BE], so $\mathrm{rad}\ge5$. It must have $\mathrm{diam}\le2\,\mathrm{rad}-3$, by [YL]. By [CPS, Lemma 2.1] a vertex of degree 7 forces $n\ge2\,\mathrm{rad}+5$, so $n\ge15$.

What remains.

- The bag inequality $R'(H)\ge\mathrm{rad}(C(H))+1$ for all bags. By Proposition R it would give $R'\ge\mathrm{rad}-\tfrac12$, and hence (F), for all connected graphs. It holds for all 5470 bags (up to isomorphism) with at most 9 core vertices, but we have no proof beyond the cases of Theorem 2.
- Maximum degree 7. Demands of 6-vertices reach $\tfrac29$ and a 7-vertex that is a local maximum can end at $-\tfrac59$. The disjoint-star argument of Section 8 then loses too much; a different choice of forests would be needed.
- Cyclomatic number 7 and above. Theorem 2(iii) uses the cyclomatic bound only to limit the number of vertices of degree 6, 7 and 8, and so the total negative charge; larger budgets need better forests.

## 12. Reproduce

Everything was checked by the program `rrverify.c` in this folder, which reads graphs from nauty's `geng` and canonical forms from `labelg`. It uses exact rational arithmetic for $R'$ and for all discharging quantities; only $R$ itself is computed in long double, with tolerance $10^{-9}$.

```
gcc -O2 -o rrverify rrverify.c -lm
./rrverify all full > rrverify_output.txt
```

The program calls `nauty-geng` and `nauty-labelg` (the Debian and Ubuntu names). Set the environment variables `GENG` and `LABELG` to use other names. The run took 421 seconds on one core. The output is `rrverify_output.txt`, and it ends with `failed checks: 0`. Each check also exists as a separate mode (`graphs N`, `bags C`, `local`, `sharp`, `random SEED COUNT KIND`; see the head of the source).

What is checked.

| Section of the output | Objects | What is checked |
| --- | --- | --- |
| 1, 2, 2a | all connected graphs with 2 to 10 vertices (11,716,571 with 10 vertices; 4,992,383 of them with maximum degree at most 6) | Theorem 1(i) and (ii) on every graph, inside and outside the class; equality cases; [CPS, Lemma 2.1]; [Id]; [CPS, Lemma 2.5] at every cut vertex and component; the reduction of Section 9 with [CPS, Lemma 2.4], [Cut], [BE], the degree bounds for $G'$ and the even-path step; Steps 4–6 of Section 4 (the tree $T$, [CPS, Lemma 5.1], the path computation, and that the graphs $H_ {B}$ of critical graphs are bags) |
| 3 | all bags with 3 to 9 core vertices: 0, 1, 5, 12, 80, 504, 5468 pairs (core up to isomorphism, labelled pendant set), that is 0, 1, 4, 10, 67, 435, 4953 bags up to isomorphism | bag axioms by direct computation; (B0); (B1) against direct recomputation; (C1)/(C2); (B2), (L3), (L3′), (L4), (L4′); (D3)–(D8) and (S5)–(S7) on the actual discharging; Theorem 2 and the forests used in its proof; the bag inequality for every bag |
| 4 | all local configurations of degrees 3 to 8 allowed by (C1) | maximal demands and minimal final charges, compared with Section 6 |
| 5 | the Z-W-X bags for z between 3 and 80 | bag axioms, $R'=c/2-\beta/60$, the bag inequality |
| 6 | 120,000 random graphs of nine kinds (maximum degree at most 6, 7 or 8; perturbed Z-W-X graphs; trees with up to 6 extra edges; trees of subcubic blocks), reduced by deleting non-critical edges and extra branches; 17,882 bags extracted, with cores of up to 89 vertices and up to 28 bad vertices | Theorem 1 directly on the graphs in its class; Section 4 Steps 4–6 on the reduced graphs; all checks of section 3 of the output on the extracted bags |

Outcome: no failed check.

## 13. Status

- Not peer reviewed.
- The proof depends on the cited results of [CPS], above all Lemmas 2.4, 2.5 and 5.1 and the computation at the end of their Section 5, and on [BE]. Section 4 re-derives the parts of [CPS] that need to be adapted, and the program checks them on all graphs with at most 10 vertices.
- Computer checks: all connected graphs with at most 10 vertices; all bags with at most 9 core vertices; all local discharging configurations; 120,000 random graphs and 17,882 random bags with cores of up to 89 vertices. These checks support the hand proofs; the proofs do not depend on them, except for the remark in Section 11 that uses the graphs with at most 10 vertices.
- Prepared with assistance from Claude (Anthropic), including the computer checks and a referee pass over every step.

## 14. Prior work

The framework ($R'$, bags, Proposition R) is that of [CPS]; the idea of first deleting branches at cut vertices is also in [D2]. What is added here is Theorem 2 for maximum degree 5 and 6, and for maximum degree 7 and 8 under the cyclomatic budget, and the resulting Theorem 1.

We found no earlier source for any of the following: (F), (CH) or (CH+) for graphs of maximum degree 5 or 6; the same for graphs whose blocks all have maximum degree at most 3, beyond cacti; (F) for graphs with cyclomatic number 5 or 6 without a degree bound; (CH+) for graphs with cyclomatic number 2 to 6; Theorem 2 beyond maximum degree 4. We searched the web and arXiv in December 2026 for the radius conjecture, its variants with $R'$ and with the harmonic index, and later work on the papers listed above. Some publisher and repository sites could not be reached, so this describes our search, not the literature. A paper of November 2026 [Cz, Conjecture 7] still lists (CH) as open.

## References

- [BE] B. Bollobás, P. Erdős, Graphs of extremal weights, Ars Combin. 50 (1998) 225–233.
- [CH] G. Caporossi, P. Hansen, Variable neighborhood search for extremal graphs. 1. The AutoGraphiX system, Discrete Math. 212 (2000) 29–44.
- [CPS] M. Cygan, M. Pilipczuk, R. Škrekovski, On the inequality between radius and Randić index for graphs, MATCH Commun. Math. Comput. Chem. 67 (2012) 451–466. https://match.pmf.kg.ac.rs/electronic_versions/Match67/n2/match67n2_451-466.pdf
- [Cz] T. Cazenave, Lemmas and conjectures in spectral graph theory, arXiv:2611.03879 (2026), Conjecture 7. https://arxiv.org/abs/2611.03879
- [D1] M. I. Doig, Randić index, radius, and diameter for cactus graphs, arXiv:2107.00071. https://arxiv.org/abs/2107.00071
- [D2] M. I. Doig, Block eccentricity, a radius bound, and an application to the Randić index, arXiv:2309.11613. https://arxiv.org/abs/2309.11613
- [DHAH] T. Dehghan-Zadeh, H. Hua, A. R. Ashrafi, N. Habibi, Remarks on a conjecture about Randić index and graph radius, Miskolc Math. Notes 14 (2013) 845–850.
- [DLS] Z. Dvořák, B. Lidický, R. Škrekovski, Randić index and the diameter of a graph, European J. Combin. 32 (2011) 434–442. https://kam.mff.cuni.cz/~bernard/pub/index.pdf
- [DTZ] H. Deng, Z. Tang, J. Zhang, On a conjecture of Randić index and graph radius, Filomat 29 (2015), no. 6, doi:10.2298/FIL1506369D. https://arxiv.org/abs/1210.2543
- [F] S. Fajtlowicz, On conjectures of Graffiti, Discrete Math. 72 (1988) 113–118.
- [LG] B. Liu, I. Gutman, On a conjecture on Randić indices, MATCH Commun. Math. Comput. Chem. 62 (2009) 143–154. https://match.pmf.kg.ac.rs/electronic_versions/Match62/n1/match62n1_143-154.pdf
- [YL] Y. Yang, L. Lu, The Randić index and the diameter of graphs, Discrete Math. 311 (2011). https://arxiv.org/abs/1104.0426
- [YoL] Z. You, B. Liu, On a conjecture of the Randić index, Discrete Appl. Math. 157 (2009) 1766–1772.
