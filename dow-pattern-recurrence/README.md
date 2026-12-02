# Double occurrence words with a fixed pattern recurrence index: Conjecture 6.1 of arXiv:2612.00880 and polynomiality for every index

**Status.** This proof has not been peer reviewed. It was prepared with help from Claude, an AI model made by Anthropic. The proof is complete, apart from one small finite computation, which the program in this folder carries out in two independent ways.

**Priority.** A Lean formalization that claims Theorem 1 was merged into the-omega-institute/trureturing (pull request #38397) on 2 December 2026 at 16:39 UTC, before this write-up; see Section 7. We have not audited it. Theorems 2 and 3 do not appear there, as far as we found.

## 1. The conjecture

Source: T. Cohen-Rider, M. Riehl, K. Wang Hu, *Pattern Recurrence Indices of Double Occurrence Words*, arXiv:2612.00880v1 [cs.DM], submitted 1 December 2026, Section 6.

> **Conjecture 6.1.** For every integer $`n \ge 3`$, the number of leximin DOWs of size $`n`$ with pattern recurrence index two is
> ```math
> a_{n,2} = \tfrac{7}{3}n^3 - 6n^2 - \tfrac{7}{3}n + 10 .
> ```

The paper checked the formula against exhaustive data for $`n \le 9`$. Its conclusion asks "whether the conjectured expression for words with pattern recurrence index two can be established by characterizing equivalent insertions, and whether similar expressions can be obtained for larger fixed indices."

## 2. Results

Write $`a_{n,k}`$ for the number of leximin DOWs of size $`n`$ with pattern recurrence index $`k`$.

**Theorem 1 (Conjecture 6.1).** For every $`n \ge 3`$,
```math
a_{n,2} = \frac{7n^3 - 18n^2 - 7n + 30}{3}.
```

**Theorem 2 (every fixed index).** For every $`k \ge 1`$ there is a polynomial $`P_k`$ of degree at most $`3k-3`$ such that $`a_{n,k} = P_k(n)`$ for all $`n \ge 3k-1`$.

**Theorem 3 (index 3).** For every $`n \ge 5`$,
```math
a_{n,3} = \frac{(n-3)\,(121n^5 - 756n^4 + 667n^3 + 1196n^2 + 8092n - 18680)}{120}.
```
The formula fails at $`n = 4`$, where it gives 49 instead of 48, and at $`n = 3`$, where it gives 0 instead of 1.

**What is proved by argument and what is computed.**

- Theorem 2 is proved by pure argument.
- Theorem 1 combines Theorem 2's argument for $`k=2`$, which shows the count is a cubic for $`n \ge 5`$, with a finite computation that identifies the cubic. We identify it in two independent ways:
  - from exhaustive counts at $`n = 5,6,7,8`$;
  - by a symbolic sum over the 278 "patterns" listed by computer.
  
  The cases $`n = 3, 4`$ are counted directly.
- Theorem 3 combines Theorem 2 for $`k=3`$, which gives a polynomial of degree at most 6 for $`n \ge 8`$, with exact counts.
  - **Fitting.** The sextic is the unique polynomial of degree at most 6 that matches the exact counts at $`n = 8, 9, \dots, 14`$.
  - **Checks only.** The values at $`n = 15, 16`$ are consistency checks; the proof does not need them.
  - **Small cases.** The cases $`n = 5, 6, 7`$ are verified directly against exact counts.

## 3. Definitions

These follow Section 2 of the paper.

- **DOW.** A *double occurrence word* (DOW) is a word in which every symbol that occurs, occurs exactly twice. Its *size* is the number of distinct symbols.
- **Repeat and return patterns.** A nonempty word $`\alpha`$ is a *repeat pattern* of $`w`$ if $`w = u\alpha v\alpha z`$. It is a *return pattern* if $`w = u\alpha v\alpha^R z`$. Here $`u, v, z`$ may be empty.
- **Reduction.** A *reduction* deletes the two occurrences of $`\alpha`$, leaving $`uvz`$.
- **Index.** The *pattern recurrence index* $`\mathrm{PI}(w)`$ is the least number of reductions that take $`w`$ to the empty word.
- **Repeat and return words.** A *repeat word* has the form $`\alpha\alpha`$, and a *return word* has the form $`\alpha\alpha^R`$.
- **Leximin.** Relabelling symbols does not change $`\mathrm{PI}`$. A *leximin* DOW is the lexicographically least member of its relabelling class, so its symbols first appear in the order $`1, 2, \dots, n`$. There are $`(2n-1)!!`$ leximin DOWs of size $`n`$.

**Chord picture.** Think of a DOW of size $`n`$ as $`n`$ chords on positions $`1, \dots, 2n`$. Each symbol $`c`$ is a chord with endpoints $`l(c) < r(c)`$.

In a reduction $`w = u\alpha v\alpha' z`$, every symbol of $`\alpha`$ occurs once in each block. So the first block consists of left endpoints and the second block of right endpoints.

## 4. Proof

### Step 0. Index 1

$`\mathrm{PI}(w) = 1`$ exactly when one reduction leaves the empty word, that is, when $`w = \alpha\alpha`$ or $`w = \alpha\alpha^R`$. For $`n \ge 2`$ the leximin words of this kind are exactly $`12\cdots n\,12\cdots n`$ and $`12\cdots n\,n\cdots 21`$, and these two are distinct. So for $`n \ge 2`$,
```math
a_{n,2} = f(n) - 2, \qquad f(n) := \#\{\text{leximin DOWs of size } n \text{ with } \mathrm{PI} \le 2\}.
```

### Step 1. Twins and bundles

**Twins.** Two distinct chords $`c, d`$ are *twins* if $`|l(c)-l(d)| = 1`$ and $`|r(c)-r(d)| = 1`$. The pair is *crossing* if $`l(c)<l(d) \iff r(c)<r(d)`$, and *nesting* otherwise. Equivalently, $`\{c,d\}`$ is a repeat pattern (crossing) or a return pattern (nesting) whose two blocks are adjacent pairs of positions.

**(T1) Order of endpoints.** If $`c, d`$ are twins with $`l(d) = l(c)+1`$, then $`r(c) \ne l(d)`$. So both right endpoints come after both left endpoints.

**(T2) At most two twins.** A chord $`c`$ has at most two twins: at most one with left endpoint $`l(c)-1`$ and at most one with left endpoint $`l(c)+1`$.

**(T3) Same-type fact.** Suppose $`c \sim d`$ and $`d \sim e`$ are twin pairs with $`c \ne e`$. Then:
- $`\{l(c), l(e)\} = \{l(d)-1, l(d)+1\}`$ and $`\{r(c), r(e)\} = \{r(d)-1, r(d)+1\}`$;
- the two pairs have the same type.

*Proof.* The two sets follow from (T2). Say $`l(c) = l(d)-1`$. If $`r(c) = r(d)-1`$, then $`r(e) = r(d)+1`$ and both pairs are crossing. If $`r(c) = r(d)+1`$, then $`r(e) = r(d)-1`$ and both pairs are nesting. ∎

**(T4) Bundles.** The connected components of the twin graph are called *bundles*.

- Every chord has degree at most 2, so each bundle is a path or a cycle.
- Along a path, (T3) forces the left endpoints to be consecutive positions in monotone order. So a cycle is impossible.
- By (T3) all links of a bundle $`c_1 - c_2 - \cdots - c_s`$ have one type $`\tau`$.
- The left endpoints form one block of consecutive positions, and so do the right endpoints.
- The bundle reads $`c_1\cdots c_s`$ in the first block. In the second block it reads $`c_1\cdots c_s`$ if $`\tau`$ is crossing and $`c_s\cdots c_1`$ if $`\tau`$ is nesting.

**Collapse and expansion.**

- *Collapse.* Replace each bundle's two blocks by a single chord. This gives a DOW $`D`$ on $`t`$ chords, where $`t`$ is the number of bundles. Relabel $`D`$ in leximin order. Let $`s_i \ge 1`$ be the size of the bundle that became chord $`i`$, and let $`\tau_i`$ be its type when $`s_i \ge 2`$.
- *Expansion.* Conversely, $`E(D,s,\tau)`$ replaces chord $`i`$ of $`D`$ by a *group* of $`s_i`$ chords, written $`1\cdots s_i \,/\, 1\cdots s_i`$ (crossing) or $`1\cdots s_i \,/\, s_i\cdots 1`$ (nesting).
- *Bijection.* Every word equals the expansion of its collapse, up to relabelling. A word's symbols are ordered by first occurrence, so no label ambiguity arises. Hence $`w \mapsto (D,s,\tau)`$ is a bijection from leximin DOWs of size $`n`$ onto the *valid* triples with $`\sum s_i = n`$. A triple is *valid* if the bundles of $`E(D,s,\tau)`$ are exactly its groups.
- *Validity criterion.* Each group is a twin chain of the prescribed type. So a triple is valid if and only if **no chord of one group is a twin of a chord of another group**.

### Step 2. At most $`3k-2`$ bundles

**Lemma 2.** If $`\mathrm{PI}(w) \le k`$ with $`k \ge 1`$, then $`w`$ has at most $`3k-2`$ bundles.

*Proof.* Let $`\mu(w)`$ be the least number of twin chains, meaning paths in the twin graph, that cover all chords. Every chain lies in a single bundle and every bundle is a chain, so $`\mu(w)`$ equals the number of bundles.

Take an optimal reduction sequence $`w = w_0 \to w_1 \to \cdots \to w_m = \varepsilon`$ with $`m \le k`$. Read it backwards: $`w_{i-1}`$ arises from $`w_i`$ by inserting blocks $`X`$ and $`Y`$ of new symbols, where $`Y = X`$ or $`Y = X^R`$.

1. **The new chords form one chain.** Consecutive letters of $`X`$ are adjacent in $`X`$ and in $`Y`$, so they are twins.
2. **Each gap breaks at most one link.** $`X`$ and $`Y`$ go into at most two gaps of $`w_i`$. A twin link of $`w_i`$ survives in $`w_{i-1}`$ unless a gap separates its two adjacent left endpoints or its two adjacent right endpoints. A gap between positions $`q`$ and $`q+1`$ can only separate the chords at $`q`$ and $`q+1`$. So each gap breaks at most one link of a chain cover, and each broken link splits one chain into two.

Hence $`\mu(w_{i-1}) \le \mu(w_i) + 3`$. Also $`\mu(w_{m-1}) = 1`$, because $`w_{m-1}`$ is a repeat or return word, which is a single chain. Therefore $`\mu(w) \le 1 + 3(m-1) \le 3k-2`$. ∎

### Step 3. Stability

**Lemma 3.** Let $`(D,s,\tau)`$ be a triple with $`s_i \ge 2`$, and let $`s' = s + e_i`$. Then:

- (a) $`(D,s,\tau)`$ is valid if and only if $`(D,s',\tau)`$ is valid;
- (b) $`\mathrm{PI}(E(D,s',\tau)) = \mathrm{PI}(E(D,s,\tau))`$.

*Setup.* Let $`w = E(D,s,\tau)`$, and let group $`i`$ be the chain $`P = p_1, \dots, p_s`$ in first-block order. $`E(D,s',\tau)`$ is obtained from $`w`$ by inserting one new chord $`p'`$:

- in the first block, immediately after $`p_1`$;
- in the second block, immediately after $`p_1`$ if $`\tau`$ is crossing, and immediately before $`p_1`$ if $`\tau`$ is nesting.

Since $`s \ge 2`$, both new positions lie strictly inside the blocks of $`P`$, between $`p_1`$ and $`p_2`$.

More generally, inserting a $`\tau`$-twin next to *any* $`p_j`$, on either side, gives the same word up to relabelling. The result is again the two blocks of a $`\tau`$-chain of length $`s+1`$, and nothing else changes.

*Proof of (a).* Two positions that are adjacent in $`w`$ and not both occupied by chords of $`P`$ stay adjacent after the insertion. The two new positions are adjacent only to chords of $`P`$. So a pair of chords from different groups is a twin pair in $`w`$ if and only if it is one in $`E(D,s',\tau)`$, and $`p'`$ belongs to no such pair. The validity criterion of Step 1 then gives (a). ∎

*Proof of (b), first inequality.* We show $`\mathrm{PI}(E(D,s',\tau)) \ge \mathrm{PI}(w)`$. Deleting a chord never increases $`\mathrm{PI}`$; this is Lemma 3.2 of the paper. Delete the chord from every word of an optimal sequence. A pattern $`\alpha`$ of $`w_j`$ becomes $`\alpha`$ minus that chord, which is still a pattern with the same kind of blocks. If $`\alpha`$ was that chord alone, skip the step. Deleting $`p'`$ from $`E(D,s',\tau)`$ gives $`w`$. ∎

*Proof of (b), second inequality.* We show $`\mathrm{PI}(E(D,s',\tau)) \le \mathrm{PI}(w)`$. Let $`w = w_0 \to \cdots \to w_m = \varepsilon`$ be optimal, where step $`j`$ removes the chord set $`\alpha_j`$.

1. **Choose the step.** Let $`t`$ be the first step with $`\alpha_t \cap P \ne \emptyset`$, and pick $`p \in \alpha_t \cap P`$. Let $`w''`$ be $`w`$ with a $`\tau`$-twin $`p'`$ of $`p`$ inserted next to $`p`$. By the setup, $`w''`$ is $`E(D,s',\tau)`$ up to relabelling.
2. **Earlier steps.** Consider the steps $`j < t`$. For $`j < t`$ we have $`p \notin \alpha_j`$, and $`p'`$ sits right beside $`p`$ at both of its endpoints. So $`p'`$ never falls between two consecutive letters of a block of $`\alpha_j`$. The same reductions therefore apply to $`w''`$ and give $`w_j`$ with $`p'`$ still beside $`p`$.
3. **The chain is intact.** At step $`t`$ the chain $`P`$ is untouched. All chords of $`P`$ are present in $`w_{t-1}`$. Deleting other chords never separates positions inside $`P`$'s blocks, so $`P`$ is still a $`\tau`$-chain. Hence $`p`$ has a $`\tau`$-twin $`r \in P`$.
4. **Single-chord step.** Suppose $`|\alpha_t| = 1`$. Then $`\{p, p'\}`$ is a repeat pattern ($`\tau`$ crossing) or a return pattern ($`\tau`$ nesting) with contiguous blocks. Removing it gives $`w_t`$.
5. **Longer step.** Suppose $`|\alpha_t| \ge 2`$.
   - Let $`q`$ be a neighbour of $`p`$ inside its block of $`\alpha_t`$. Then $`q`$ is also adjacent to $`p`$ in the other block, so $`q`$ is a twin of $`p`$, crossing if $`\alpha_t`$ is a repeat and nesting if it is a return.
   - If $`q = r`$, the type is $`\tau`$. If $`q \ne r`$, (T3) shows the type is $`\tau`$.
   - So $`\alpha_t`$ is a repeat pattern when $`\tau`$ is crossing and a return pattern when $`\tau`$ is nesting.
   - Insert $`p'`$ beside $`p`$ in both blocks of $`\alpha_t`$. Write $`X = x_1\cdots x_m`$ with $`p = x_j`$. Then $`X'' = x_1\cdots x_j\,p'\,x_{j+1}\cdots x_m`$, and the second block becomes $`X''`$ (crossing) or $`x_m\cdots x_{j+1}\,p'\,x_j\cdots x_1 = (X'')^R`$ (nesting).
   - So $`\alpha_t \cup \{p'\}`$ is a pattern of the right kind, its blocks are contiguous, and removing it gives $`w_t`$.
6. **Conclusion.** The remaining steps are unchanged, so $`w''`$ reaches $`\varepsilon`$ in $`m`$ steps. ∎

### Step 4. Polynomiality

**Patterns.** A *pattern* is a triple $`(D,\sigma,\tau)`$ where:
- $`D`$ is a leximin DOW on $`t`$ chords;
- $`\sigma_i \in \{\text{one}, \text{big}\}`$ records whether $`s_i = 1`$ or $`s_i \ge 2`$;
- $`\tau`$ gives the types of the big chords.

By Lemma 3, used repeatedly, both validity and $`\mathrm{PI}`$ of $`E(D,s,\tau)`$ depend only on the pattern of $`s`$.

**The count as a sum.** Let $`\mathcal P_k`$ be the set of valid patterns whose expansions have $`\mathrm{PI} \le k`$. Lemma 2 gives $`t \le 3k-2`$, so $`\mathcal P_k`$ is finite. For a pattern with $`o`$ ones and $`b`$ bigs, the number of size vectors with total $`n`$ is the number of compositions of $`n - o`$ into $`b`$ parts that are each at least 2:
```math
c_{o,b}(n) = \binom{n-o-b-1}{b-1} \quad (b \ge 1), \qquad c_{o,0}(n) = [\,n = o\,].
```
Therefore
```math
\#\{\text{leximin } w \text{ of size } n : \mathrm{PI}(w) \le k\} = \sum_{(D,\sigma,\tau) \in \mathcal P_k} c_{o,b}(n).
```

**When the sum is a polynomial.**
- For $`b \ge 1`$, $`c_{o,b}(n)`$ agrees with the polynomial $`\binom{x}{b-1}`$, $`x = n-o-b-1`$, of degree $`b - 1 \le 3k-3`$, as soon as $`x \ge 0`$, that is, $`n \ge t+1`$. When $`0 \le x < b-1`$, both sides are 0.
- For $`b = 0`$, $`c_{o,0}(n)`$ vanishes for $`n > t`$.

So for $`n \ge 3k-1`$ the number of words with $`\mathrm{PI} \le k`$ is a polynomial in $`n`$ of degree at most $`3k-3`$.

*Proof of Theorem 2.* $`a_{n,k}`$ is the count for $`\mathrm{PI} \le k`$ minus the count for $`\mathrm{PI} \le k-1`$. The first is a polynomial for $`n \ge 3k-1`$ and the second for $`n \ge 3k-4`$. ∎

### Step 5. Identifying the cubic (Theorem 1)

For $`k = 2`$ we have $`t \le 4`$, so $`f(n)`$ is a polynomial of degree at most 3 for $`n \ge 5`$. Two independent identifications follow, and both are carried out by `dowverify.c`.

**(i) From exhaustive counts.** Enumerating all $`(2n-1)!!`$ leximin words and deciding $`\mathrm{PI}`$ from the definition gives $`f(5), f(6), f(7), f(8) = 142, 286, 502, 804`$. The only cubic through these four values is
```math
f(n) = \frac{7n^3 - 18n^2 - 7n + 36}{3}.
```

**(ii) From the explicit pattern sum.**
- The program lists all 8940 patterns with $`t \le 4`$.
- It decides validity and $`\mathrm{PI} \le 2`$ on explicit expansions, with every big group of size 2 and again of size 3. The two sizes always agree, as Lemma 3 predicts.
- It finds 278 valid patterns with $`\mathrm{PI} \le 2`$. Their numbers $`N_{o,b}`$ are shown below; patterns with $`b = 0`$ matter only for $`n \le 4`$.

| $`(o,b)`$ | (0,1) | (0,2) | (0,3) | (0,4) | (1,1) | (1,2) | (1,3) | (2,1) | (2,2) | (3,1) | (1,0) | (2,0) | (3,0) | (4,0) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $`N_{o,b}`$ | 2 | 10 | 28 | 14 | 8 | 56 | 44 | 32 | 50 | 24 | 1 | 1 | 4 | 4 |

Summing gives, symbolically,
```math
\sum_{b \ge 1} N_{o,b}\binom{n-o-b-1}{b-1} = \tfrac73 n^3 - 6n^2 - \tfrac73 n + 12 .
```
The program checks this identity numerically for every $`3 \le n \le 63`$, including the $`b=0`$ terms. For $`n \ge 5`$ both sides are polynomials of degree at most 3, so agreement at four values already proves it.

**Small cases and conclusion.** For $`n = 3, 4`$ the direct counts are $`a_{3,2} = 12`$ and $`a_{4,2} = 54`$, which agree with the formula. With Step 0, this proves Theorem 1. ∎

### Theorem 3 (index 3)

By Theorem 2, $`a_{n,3}`$ is a polynomial of degree at most 6 for $`n \ge 8`$.

- **Fitting data.** The exact counts at $`n = 8, \dots, 14`$ (table below) determine that polynomial, because a polynomial of degree at most 6 is fixed by 7 values. The program checks that the stated sextic takes exactly these 7 values (Part E), so the sextic is that polynomial. Lagrange interpolation through the same 7 points returns the same sextic.
- **Small cases.** For $`n = 5, 6, 7`$ the exact counts 678, 4453 and 18128 agree with it, and these cases are proved by direct count.
- **Checks only.** The counts at $`n = 15, 16`$ also agree. They were not used in the fit.
- **Source of the counts.** The exact counts come from a complete generation of the leximin words with $`\mathrm{PI} \le 3`$, made by inverting reductions; this is Part B of the program. For $`n \le 9`$ they are confirmed by exhaustive enumeration (Part A) and by Table 1 of the paper.

## 5. Exact counts

$`\#\mathrm{PI}{=}1 = 2`$ for all $`n \ge 2`$. "Formula" means Theorem 1 or Theorem 3. Rows with $`n \le 9`$ were also obtained by exhaustive enumeration, and they agree with Table 1 of the paper.

| $`n`$ | $`(2n-1)!!`$ | $`a_{n,2}`$ | Theorem 1 | $`a_{n,3}`$ | Theorem 3 |
|---|---|---|---|---|---|
| 2 | 3 | 1 | – | 0 | – |
| 3 | 15 | 12 | 12 | 1 | 0 (formula not valid) |
| 4 | 105 | 54 | 54 | 48 | 49 (formula not valid) |
| 5 | 945 | 140 | 140 | 678 | 678 (direct) |
| 6 | 10,395 | 284 | 284 | 4453 | 4453 (direct) |
| 7 | 135,135 | 500 | 500 | 18128 | 18128 (direct) |
| 8 | 2,027,025 | 802 | 802 | 55519 | 55519 (fit) |
| 9 | 34,459,425 | 1204 | 1204 | 141104 | 141104 (fit) |
| 10 | 654,729,075 | 1720 | 1720 | 314349 | 314349 (fit) |
| 11 | 13,749,310,575 | 2364 | 2364 | 634760 | 634760 (fit) |
| 12 | 316,234,143,225 | 3150 | 3150 | 1187661 | 1187661 (fit) |
| 13 | 7,905,853,580,625 | 4092 | 4092 | 2090698 | 2090698 (fit) |
| 14 | 213,458,046,676,875 | 5204 | 5204 | 3501069 | 3501069 (fit) |
| 15 | 6,190,283,353,629,375 | 6500 | 6500 | 5623480 | 5623480 (check) |
| 16 | 191,898,783,962,510,625 | 7994 | 7994 | 8718827 | 8718827 (check) |

## 6. Reproduce

```sh
gcc -O2 -o dowverify dowverify.c
./dowverify 9 16 20000 > output.txt     # about 3.5 minutes of CPU time on one core
```

The three arguments are:
- the largest $`n`$ for exhaustive enumeration (9 means 34,459,425 words);
- the largest $`n`$ for generating the $`\mathrm{PI} \le 3`$ sets (at most 16);
- the number of random tests of Lemma 3.

`output.txt` in this folder is the output of exactly this command. The program has five parts:

- **Part A.** Exhaustive classification of every leximin DOW with $`n \le 9`$ into $`\mathrm{PI} = 1, 2, 3, \ge 4`$, straight from the definition: every reduction is tried, recursively.
- **Part B.** Exact sets of leximin words with $`\mathrm{PI} \le 1, 2, 3`$ for $`n \le 16`$. The words with $`\mathrm{PI} \le k`$ are obtained by inserting every repeat or return block pair into every word with $`\mathrm{PI} \le k-1`$, then canonicalizing and deduplicating.
- **Part C.** The pattern enumeration and pattern sum of Step 5(ii), with the size-2 against size-3 stability check.
- **Part D.** Random tests of Lemma 3(a) and (b) and of deletion monotonicity, with exact $`\mathrm{PI}`$ computed by dynamic programming over subsets of symbols.
- **Part E.** Comparison of both formulas with the data of Parts A and B. The two `MISMATCH` lines, for $`k=3`$ at $`n = 3, 4`$, are expected, since Theorem 3 is stated only for $`n \ge 5`$.

## 7. Prior work

- **The source paper.** arXiv:2612.00880 states the conjecture and Table 1 ($`n \le 9`$). It also contains the deletion lemma (its Lemma 3.2) that we reprove in Step 3, and the maximal-reduction theorem, which we do not use. The motivating heuristic in its Section 6 builds index-2 words by inserting a pattern into an index-1 word. Our Lemmas 2 and 3 make that idea precise through bundles.
- **Related work.** D. A. Cruz, M. M. Ferrari, N. Jonoska, L. Nabergall, M. Saito, *Insertions yielding equivalent double occurrence words*, Fundamenta Informaticae 171 (2020); arXiv:1811.11739. L. Nabergall, *Patterns in Words Related to DNA Rearrangements*, M.A. thesis, USF, 2017.
- **An earlier Lean proof claim for Theorem 1.** [the-omega-institute/trureturing#38397](https://github.com/the-omega-institute/trureturing/pull/38397), "math(combinatorics): prove the index-two double-occurrence word count", by ElonSG.
  - Opened 2026-12-02 at 13:00 UTC and merged into the `dev` branch at 16:39:52 UTC, before this write-up.
  - It adds `D5/S1/Words/DoubleOccurrence/IndexTwoCount.lean`, whose theorem `conjecture_6_1` states the count for every $`n \ge 3`$.
  - Its description says the Lean proof "classifies the structures by finite typed matchings and expands them by positive length allocations", with a table of 8,937 assignments. That appears to be the same strategy as Steps 1 to 5 here.
  - We have not audited that Lean development, including the definitions of `IndexTwo` and `Leximin` in its imported modules.
  - If it is sound, it has priority for Theorem 1. The present text is an independent, human-readable proof.
  - As far as we found, Theorems 2 and 3 (all fixed indices, and the index-3 formula) do not appear there.
- **Tracker pre-registration.** [the-omega-institute/trureturing#38312](https://github.com/the-omega-institute/trureturing/issues/38312), "Preregister: count double-occurrence words of pattern recurrence index two (arXiv:2612.00880)", also by ElonSG.
  - Opened 2026-12-02 at 10:28 UTC and last updated 12:58 UTC. It is still open, with project status Backlog and one comment about Lean audit work.
  - The pull request above is its follow-up.
- **Searches.** We ran web searches for "2612.00880" and "pattern recurrence index", and GitHub searches of issues, pull requests, repositories and code. These included the repositories truth-mines, vexpaer/justsomepaper, Matthew-Eucaristo, andyst-dev/conjecture-hunting, userfypp/loose-ends, lefttosolve2/open-math-agents and Estereg/math-results. Apart from the two omega-institute items above, we found no other proof or claimed solution as of 2 December 2026, 17:04 UTC. GitHub code search indexes new commits with a delay.

## 8. Files

- `README.md`: this document.
- `dowverify.c`: the self-contained verification program (C99 with GCC's `__int128`).
- `output.txt`: its output.
