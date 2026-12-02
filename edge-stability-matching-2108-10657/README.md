# Chromatic edge stability: Conjecture 1 of arXiv:2108.10657 is false

Status: not peer reviewed, prepared with assistance from Claude (Anthropic). The counterexample was found by one pass by computer search, and comes with a hand proof. A second pass verified it with its own brute-force program (`esm_check.py`).

**Source.** S. Akbari, A. Beikmohammadi, B. Brešar, T. Dravec, M. M. Habibollahi and N. Movarraei, "On the chromatic edge stability index of graphs", [arXiv:2108.10657](https://arxiv.org/abs/2108.10657) (Aug 2021). Published in European J. Combin. 111 (2023) 103690.

## The conjecture

A **mitigating set** of a graph $`G`$ is a set $`F`$ of edges with $`\chi'(G\setminus F) < \chi'(G)`$, where the edges of $`F`$ are deleted and the vertices kept. The chromatic edge stability index $`es_{\chi'}(G)`$ is the smallest size of a mitigating set, and a mitigating set of that size is **minimum**.

> **Conjecture 1.** For every graph $`G`$ there exists a minimum mitigating set which is a matching.

The authors prove it for bipartite graphs and when $`es_{\chi'}(G) \in \{1, 2, \lfloor n/2\rfloor - 1, \lfloor n/2\rfloor\}`$. They motivate it by asking whether a minimum mitigating set can always be taken to be a smallest colour class of some proper edge colouring.

## Counterexample

Start from $`K_{3,3}`$ with parts $`\{a_1,a_2,a_3\}`$ and $`\{b_1,b_2,b_3\}`$, then:

- replace the edge $`a_1b_1`$ by the path $`a_1sb_1`$;
- replace $`a_2b_2`$ by the path $`a_2tb_2`$, and attach a pendant vertex $`p`$ to $`t`$;
- replace $`a_3b_3`$ by the path $`a_3xyzb_3`$;
- keep the other six edges.

The result $`G`$ has 12 vertices and 15 edges, maximum degree 3, and is not planar.

**Theorem.** $`\chi'(G) = 3`$ and $`es_{\chi'}(G) = 4`$, but no minimum mitigating set of $`G`$ is a matching. The smallest mitigating matching has 5 edges.

*Proof.*

1. **$`\chi'(G) = 3`$.** The colour classes $`\{a_1s, a_2b_3, a_3b_1, b_2t, xy\}`$, $`\{a_1b_2, a_2t, a_3x, b_1s, b_3z\}`$ and $`\{a_1b_3, a_2b_1, a_3b_2, pt, yz\}`$ form a proper 3-edge-colouring.
2. **$`es_{\chi'}(G) = 4`$.** If $`F`$ is mitigating, then $`G \setminus F`$ has maximum degree at most 2. So $`F`$ meets all seven vertices of degree 3, namely $`a_1, a_2, a_3, b_1, b_2, b_3, t`$, and therefore $`|F| \ge 4`$. The set $`F^* = \{a_1b_2, a_1b_3, a_2t, a_3b_1\}`$ is mitigating: $`G \setminus F^*`$ is the single path $`a_1\,s\,b_1\,a_2\,b_3\,z\,y\,x\,a_3\,b_2\,t\,p`$, which is 2-edge-colourable. But $`F^*`$ is not a matching.
3. **No 4-edge matching is mitigating.** A 4-edge matching meeting all seven degree-3 vertices has exactly one endpoint of degree at most 2. So it is a perfect matching of the degree-3 vertices minus one vertex $`v`$, plus an edge from $`v`$ to a neighbour of degree at most 2. Only $`a_1, a_3, b_1, b_3, t`$ have such neighbours, which leaves six matchings.
   - Every cycle of $`G`$ comes from a cycle of $`K_{3,3}`$, and each replaced edge became a path of even length. So a cycle of $`G`$ is odd exactly when it uses an odd number of the three subdivided paths.
   - In each of the six cases $`G \setminus M`$ still contains an odd cycle (of length 5, 7 or 11), so it needs 3 colours.

$`\blacksquare`$

**Infinite families.**

- Attaching a path of any length at $`p`$ changes nothing in the argument, since $`p`$ is an endpoint of the path $`G\setminus F^*`$. This gives connected counterexamples of every order $`n \ge 12`$. `esm_check.py` checks path lengths 1–3 directly.
- Disjoint unions of $`k`$ copies have $`es_{\chi'} = 4k`$, while their smallest mitigating matching has $`5k`$ edges.

## Verification

`esm_check.py` builds $`G`$ and computes edge-chromatic numbers exactly by backtracking. It then enumerates all edge sets by size. Output (`esm_check_output.txt`):

- $`\chi'(G) = 3`$;
- $`es_{\chi'}(G) = 4`$, with exactly 9 minimum mitigating sets, none of them a matching;
- the smallest mitigating matching has size 5;
- the same holds after attaching paths of length 1–3 at $`p`$.

The first pass confirmed the same facts with three further independent methods: a C search, an exact CP-SAT model, and a certificate script listing the six matchings with explicit odd cycles. Its search found no counterexample on 10 vertices, and $`G`$ is the only one on 12 vertices with maximum degree at most 4. It found 18 subcubic counterexamples on 14 vertices.

## Remarks

- For graphs of Class 2 ($`\chi' = \Delta + 1`$) the conjecture is true. It follows from a theorem of Mkrtchyan and Steffen (J. Graph Theory 70 (2012)): every simple graph has a maximum $`\Delta`$-edge-colourable subgraph whose complement is a matching. For such graphs a mitigating set is exactly the complement of a $`\Delta`$-edge-colourable subgraph.
- So the conjecture fails only for Class 1 graphs, as here. Whether it holds for Class 1 graphs of maximum degree at least 4 is still open; no counterexample turned up there.

## Prior work

- The only citing paper on arXiv, arXiv:2206.03953 (Akbari, Haslegrave, Javadi et al.), studies a different property of minimum mitigating sets.
- OpenAlex also lists a 2026 Discrete Mathematics paper of Abelyan and Petrosyan on planar and regular graphs, which we could not read. Our counterexample is neither planar nor regular.
- GitHub, lefttosolve.com and web searches found no report that the conjecture is false.
