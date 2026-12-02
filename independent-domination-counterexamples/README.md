# Independent domination vs. maximal matching

TxGraffiti Conjecture 3 proposed that $i(G)\leq\mu^{\ast}(G)$ for every regular graph of positive degree. Here $i(G)$ is the smallest size of a maximal independent set and $\mu^{\ast}(G)$ is the smallest size of a maximal matching. The conjecture already had cubic counterexamples. This note reproduces the blow-up construction documented by Andrew Butz and computes both parameters exactly for one family. [Original conjecture](https://arxiv.org/html/2507.17780v1#S2.SS3) · [Formal Conjectures tracking issue](https://github.com/google-deepmind/formal-conjectures/issues/6737) · [Butz's construction](https://github.com/andrewbutz22-cosmic/cubic-domination-counterexamples)

For every positive integer $t$, the graph $G_t$ below is connected and $3t$-regular with $50t$ vertices. Its parameters are $i(G_t)=16t$ and $\mu^{\ast}(G_t)=15t$, so their difference is exactly $t$.

## Construction

Take the 50-vertex cubic graph $H$ from the earlier TxGraffiti counterexample release, using the labeling in Koyar Afrasyab's paper. Its 30 literal vertices form 15 disjoint pairs. Each literal vertex has two clause neighbors, and each of the 20 clause vertices has three literal neighbors. The bundled edge list reproduces the published graph data. [Earlier release](https://doi.org/10.5281/zenodo.21852504) · [Afrasyab's paper](https://arxiv.org/html/2609.10783v1#S2) · [arXiv edge list](https://arxiv.org/src/2609.10783v1/anc/counterexample.edgelist) · [Bundled edge list](base.edgelist)

Replace each vertex $u$ of $H$ by a class $B_u$ of $t$ pairwise nonadjacent copies. For each edge $uv$ of $H$, join every vertex of $B_u$ to every vertex of $B_v$. Each copy has $t$ neighbors for each of the three neighbors of its original vertex. Paths in $H$ lift to paths between classes, and two copies in the same class share a neighbor. This proves regularity and connectivity.

## Independent domination

If a maximal independent set of $G_t$ contains one vertex of $B_u$, it contains them all. The copies share the same neighbors and are pairwise nonadjacent, so any missing copy could be added. A union of whole classes is maximal independent exactly when the corresponding original vertices form a maximal independent set of $H$. Hence $i(G_t)=t\,i(H)=16t$. The verifier checks the base value by exhibiting a size-16 independent dominating set and ruling out size 15 or less by exhaustive search.

## Minimum maximal matching

Match the copies in each literal pair one-to-one. This uses $15t$ edges and leaves only clause copies unmatched. Clause copies form an independent set, so the matching is maximal.

For the lower bound, take any maximal matching $M$. Let $a$ be the number of unmatched literal copies and $b$ the number of matched clause copies. Each unmatched literal copy is adjacent to every copy in two clause classes. Since a maximal matching leaves no edge with both endpoints unmatched, both clause classes must be fully matched.

A fully matched clause class has $3t$ literal neighbors. Its $t$ vertices use $t$ distinct literal neighbors as matching partners, so at most $2t$ of those neighbors can be unmatched. Counting pairs of an unmatched literal copy and a neighboring fully matched clause class gives $2a$ pairs. The number of fully matched clause classes is at most $b/t$, so $2a\leq 2t(b/t)=2b$. Now count the endpoints of $M$ to get

$$2|M|=(30t-a)+b\geq 30t.$$

Thus every maximal matching uses at least $15t$ edges, and the construction attains that number.

## Try it yourself

Can you make the gap exactly 7? Guess the number of vertices and the degree before running the verifier.

<details>
<summary>Reveal the answer</summary>

Use seven copies per vertex. There are 350 vertices, the degree is 21, and the two parameters are 112 and 105.

```sh
python3 verify.py --copies 7
```

</details>

Run `python3 verify.py` from this folder to check the base graph and the first three cases. The script uses Python 3.10+ and the standard library. It checks the graph structure, exhausts the search for a smaller independent dominating set in the base graph, and checks the lifted witnesses against the constructed edges. The proofs above turn those checks into exact values.

| Copies | Vertices | Degree | $i(G_t)$ | $\mu^{\ast}(G_t)$ | Gap |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 | 3 | 16 | 15 | 1 |
| 2 | 100 | 6 | 32 | 30 | 2 |
| 3 | 150 | 9 | 48 | 45 | 3 |

Chakshu Gupta's theorem gives $\gamma(G)\leq\mu^{\ast}(G)$ for the ordinary domination number in every regular degree at least seven. In particular, the family above has $\gamma(G_t)\leq\mu^{\ast}(G_t)<i(G_t)$ for $t\geq3$. [Gupta's theorem](https://arxiv.org/abs/2608.22498)

The note and verifier were prepared with assistance from Claude and Codex. They have not been peer reviewed.

## Degrees not divisible by 3

The blow-up above only reaches degrees divisible by 3. The subfolder [degrees-41-and-up](degrees-41-and-up/) uses a different 60-vertex cubic base graph and weighted blow-ups to give counterexamples in every degree $r\geq 41$, so that the conjecture now fails in every degree from 41 on. Degrees $4,5,7,8,\dots,40$ not divisible by 3 remain open.
