# Random sequential adsorption versus uniform jammed configurations: the degree-3 conjecture is false

Higuita-Diaz, López and Roldán-Correa compare two random maximal independent sets of a graph. In the *sequential* model, vertices are occupied one at a time, each chosen uniformly among those still available, and every occupied vertex blocks its neighbours. In the *static* model, a maximal independent set is chosen uniformly at random. Write $N_{\mathrm{seq}}$ and $N_{\mathrm{stat}}$ for the number of occupied vertices. [Paper](https://arxiv.org/abs/2611.14718)

Their Conjecture 5.2 says that on every graph with maximum degree at most 3 the sequential model dominates: $P(N_{\mathrm{stat}}\leq k)\geq P(N_{\mathrm{seq}}\leq k)$ for every $k$. They prove it for paths and cycles and verified it on all connected graphs with maximum degree at most 3 and at most 12 vertices.

**The conjecture is false, and the smallest counterexamples have 15 vertices.**

## The counterexample is not ours

A tree on 15 vertices that violates the conjecture was posted on 28 November 2026 in the issue tracker of `the-omega-institute/trureturing` (issue 35265), with a Lean certificate reported there. An exhaustive search run for this note found the same tree independently a few days later. What this note adds is the exhaustive part: there is nothing smaller, and the list at 15 vertices is complete.

## Results

All computations are in exact integer or rational arithmetic.

| Vertices | Connected graphs with maximum degree at most 3 | Violations |
| ---: | ---: | ---: |
| 2 to 13 | 96,846 | 0 |
| 14 | 262,044 | 0 |
| 15 | 1,016,740 | 3 |
| 16 | 4,101,318 | 0 |

The three graphs at 15 vertices, in graph6 format:

| graph6 | Shape | What happens |
| --- | --- | --- |
| ``N???C@?G?_@?p?K_@I?`` | tree | the two laws cross, so neither model dominates |
| ``N???C@?G?_P?X?CgWO?`` | one cycle, of length 5 | the static model strictly dominates |
| ``N???C@?G?_P?X?CgWC?`` | one cycle, of length 3 | the static model strictly dominates |

Each has 55 maximal independent sets, exactly one of which has size 6, and none smaller. So $P(N_{\mathrm{stat}}\leq6)=1/55$, while $P(N_{\mathrm{seq}}\leq6)=64/3375$, which is larger by $29/37125$. For the tree the inequality goes the right way at $k=7$ ($51/55$ against $8185211/10135125$), so the laws are incomparable. For the two unicyclic graphs every maximal independent set has size 6 or 7, so the static model is stochastically larger, the opposite of the conjecture.

The tree has three vertices of degree 3. One is the centre: it is joined to each of the other two by a path with two inner vertices, and it also carries a pendant path with two vertices. Each of the outer degree-3 vertices carries a leaf and a pendant path with two vertices. Its edge list is in `verify.py`.

A larger example: the tree ``ShCGGCCG??o??@??_?G?@??C??_?G???C`` on 20 vertices also violates the conjecture. Trees with maximum degree at most 3 on 16 and 18 vertices do not; this last statement comes from a floating-point run and was not repeated in exact arithmetic.

Since dominance is inherited by disjoint unions in the paper, the conjecture for disconnected graphs reduces to connected ones, so the table covers all graphs with at most 14 vertices.

## Reproduce

```sh
python3 verify.py                                   # the three 15-vertex graphs, exact fractions, brute force
g++ -O2 -o rsa_exact rsa_exact.cpp
nauty-geng -q -c -D3 15 | ./rsa_exact               # all 1,016,740 graphs on 15 vertices; a few minutes
```

`rsa_exact.cpp` counts, for every set of available vertices that can arise, the orderings that end with each number of occupied vertices, and counts maximal independent sets by size; both are integers, and the comparison of the two cumulative laws is done by cross-multiplication. It reproduces the paper's figures for all connected graphs on 6 and 7 vertices (2 and 33 graphs on which the static model dominates, 31 and 119 with equal laws). `verify.py` is a separate implementation with fractions. The `results_*.txt` files are the raw outputs.

## Status

Not peer reviewed. The counterexample itself is easy to check by hand from the edge list: find the unique maximal independent set of size 6 and compute the probability that the sequential process produces it. The note and programs were prepared with assistance from Claude.
