# Archive statements proved with an SMT solver

The archive of Cazenave's paper lists 3,798 statements as proved only under an unproved lemma. With the lemmas proved in this folder's notes ([main note](../README.md), [archive lemmas](../ARCHIVE_LEMMAS.md)) added to the archive's own library of theorems, the solver z3 proves **324** of them unconditionally. They are listed in `proved_unconditional.csv`, one row per archive id, with the statement and the lemmas used.

Each row passed three checks:

1. z3 returned unsat on the negation of the statement. The negation includes the case of any undefined subterm, so a proof also shows the expression is defined on every graph.
2. The proof was found again from its unsat core alone.
3. The hypotheses in the core are satisfiable at the invariants of an actual graph, so the proof is not vacuous.

In addition, every listed statement and every lemma encoding was evaluated numerically on all 12,112 connected graphs with at most 8 vertices, with no violation. Logarithms and non-integer powers are handled through elementary inequalities, each of which is true; rows that rely on them are marked in the column `transcendental_encoding`. `ENCODINGS.md` gives every lemma and every construct exactly as encoded; `scripts/` contains the encoder, the driver and the checks.

None of the 14,150 statements the archive lists as open has been proved unconditionally this way so far. The run on them was still in progress when this page was written.

The archive's other conditional statements mostly depend on the open conjecture of Fajtlowicz that the Randić index is at least the radius minus one, which none of the lemmas here supplies.

These are machine proofs. They have not been read by a person, and they rest on the correctness of z3 and of the encodings. Prepared with assistance from Claude.
