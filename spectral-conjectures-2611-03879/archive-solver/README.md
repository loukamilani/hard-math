# Archive statements proved with an SMT solver

The archive of Cazenave's paper lists 3,798 statements as proved only under an unproved lemma. With the lemmas proved in this folder's notes ([main note](../README.md), [archive lemmas](../ARCHIVE_LEMMAS.md)) added to the archive's own library of theorems, the solver z3 proves **324** of them unconditionally. They are listed in `proved_unconditional.csv`, one row per archive id, with the statement and the lemmas used.

Each row passed three checks:

1. z3 returned unsat on the negation of the statement. The negation includes the case of any undefined subterm, so a proof also shows the expression is defined on every graph.
2. The proof was found again from its unsat core alone.
3. The hypotheses in the core are satisfiable at the invariants of an actual graph, so the proof is not vacuous.

In addition, every listed statement and every lemma encoding was evaluated numerically on all 12,112 connected graphs with at most 8 vertices, with no violation. Logarithms and non-integer powers are handled through elementary inequalities, each of which is true; rows that rely on them are marked in the column `transcendental_encoding`. `ENCODINGS.md` gives every lemma and every construct exactly as encoded; `scripts/` contains the encoder, the driver and the checks.

**Open statements.** A second run covered all 14,150 statements that the archive lists as open (status `ouverte`). With the same three checks:

- **801** are proved unconditionally (`proved_open_unconditional.csv`);
- **1,545** more are proved using, in addition, the lemmas of the tier `sqen` in `ENCODINGS.md`. These are $`\lambda_2 \ge 0 \Rightarrow \lambda_1^2+\lambda_2^2 \le 2m-n+1`$, $`2m \ge \lambda_1^2+(\lambda_2+1)^2`$, $`m \ge \lambda_1(\lambda_2+1)`$ and $`R \ge \lambda_2+1`$, which the [main note](../README.md) derives from the theorem announced in arXiv:2607.18031. These rows are therefore conditional on that preprint (`proved_open_conditional_2607.18031.csv`).

70 further statements were proved, but the proof could not be re-confirmed from its unsat core or failed the vacuity check, so they are not listed. All 2,670 listed statements (conditional and open rows together) hold on all 12,112 connected graphs with at most 8 vertices (`numcheck_all_output.txt`). The 15 non-finite values reported there are floating-point overflows of expressions such as $`2^{2^{2^{R}}}`$.

Most of these open statements are weak inequalities between two invariants, for example $`R \le \operatorname{rank}(A)\,\lambda_1`$. The archive lists them as open only because its own prover did not reach them, so individually they are of little interest. Their value is as a cleaned-up record of which archive entries are now settled.

The archive's other conditional statements mostly depend on the open conjecture of Fajtlowicz that the Randić index is at least the radius minus one, which none of the lemmas here supplies.

These are machine proofs. They have not been read by a person, and they rest on the correctness of z3 and of the encodings. Prepared with assistance from Claude.
