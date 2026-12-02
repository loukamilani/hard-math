# Eleven open statements of the paper's archive are false

The archive that accompanies Cazenave's paper lists 14,150 machine-generated inequalities as open: neither proved nor refuted. They had been tested on all connected graphs with at most 9 vertices and on structured families with up to 2000 vertices. [Archive](https://www.lamsade.dauphine.fr/~cazenave/papers/preuves_spectrales.zip)

We tested all 14,150, together with the 3,798 statements the archive proves only under an unproved lemma, on further classes of connected graphs:

- every graph with 10 vertices (11,716,571 graphs);
- every tree with 10 to 20 vertices;
- every graph with maximum degree at most 3 and 10 to 13 vertices;
- every bipartite graph with 11 vertices;
- every graph with 11 vertices and either at most 13 or at least 48 edges.

Thirteen statements fail. Two of them, ids 20829 and 723906, are both forms of item 2 of the main note, $\lambda_2\leq\mu_1-2$, whose counterexample is due to Sadullo. The other eleven are listed below. Some of them are rewritings of the same inequality, so they amount to five distinct inequalities.

| Inequality | Archive ids | Counterexample (graph6) | Vertices | Left side | Right side |
| --- | --- | --- | ---: | ---: | ---: |
| $\lambda_2\leq\mathrm{rk}^{R/8}$ | 720695, 732667, 736731, 738071 | ``I?ouPzMLo`` | 10 | 3 | 2.99544 |
| $\lambda_2\leq R-\mathrm{rad}/2$ | 861166, 1053490 | ``ICdcrHdu?`` | 10 | 3.51711 | 3.48205 |
| $\lambda_2\leq(\log\mathrm{rk})^{R/2}$ | 121183, 123215, 715458 | ``JiPC?CA?_C?`` (a tree) | 11 | 2 | 1.98892 |
| $\mu_2\leq1+2^{\lambda_1}$ | 753029 | ``MhG`@A??G@?C?G?G?`` (a tree) | 14 | 7 | 6.96191 |
| $\lambda_2\leq(\log\mathrm{rk})^{\lambda_1}$ | 120595 | ``RiPAA@?OC??@?A?A?@??O?A??G??O?`` (a tree) | 19 | 2.82843 | 2.80922 |

The archive writes the first inequality in four ways, for instance as $\lambda_2\leq(\sqrt{\sqrt{\sqrt{\mathrm{rk}}}})^{R}$, and the third in three ways. The script evaluates each of the eleven exactly as it is written in the archive. The second inequality appears as $\mathrm{rad}\leq2(R-\lambda_2)$ and as $\lambda_2\leq R-\mathrm{rad}/2$. It is the most natural of the five, a strengthening of item 1 of the main note that brings in the radius. Its counterexample has 10 vertices, 19 edges, radius 3 and full rank.

Since the archive's authors tested every graph with at most 9 vertices, the counterexamples with 10 vertices have the smallest possible order. For the three tree counterexamples, no graph with at most 10 vertices and no smaller tree is a counterexample.

`archive_refutations.py` recomputes every invariant from the graph6 string: the rank exactly, eigenvalues to 50 digits. It then evaluates each archive statement literally. `results_archive_refutations.txt` is its output. The search itself was run with a separate evaluator of the archive's formula language. That evaluator was validated by reproducing the archive's recorded margins on all connected graphs with at most 9 vertices; it matched exactly on 16,369 of the 17,948 statements and never exceeded them.

We found no earlier refutation of these eleven statements. The archive's index still lists them as open, and a web search turned up nothing. Not peer reviewed; prepared with assistance from Claude.
