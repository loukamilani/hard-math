# Cycles in the binary de Bruijn graph: the three Bryant–Christensen conjectures (1983)

Status: not peer reviewed, prepared with assistance from Claude (Anthropic). The proof was written by one pass. A second pass refereed the argument line by line, recomputed every value with its own program (`dbcount.c`), and replaced the hand census in the last step by a periodicity argument that the computation checks. A credit note: an unreviewed Lean submission for the same problem is pending on lefttosolve.com (see *Prior work*).

## The problem

Let $`T(n,k)`$ be the number of cycles of length $`k`$ in the directed binary de Bruijn graph of order $`n`$. Equivalently, it is the number of cycles of length $`k`$ that a general $`n`$-stage binary feedback shift register can produce. This is OEIS [A344018](https://oeis.org/A344018). P. R. Bryant and J. Christensen, *The enumeration of shift register sequences*, J. Combin. Theory Ser. A 35 (1983) 154–172, proved formulas for $`T(k-2,k)`$ and $`T(k-3,k)`$. On the basis of computer results they conjectured the next three. As recorded in A344018 (revision #47):

> Conjecture 1: T(k-4,k) = A001037(k) - 4\*A346018(k,3) - 2\*gcd(k,2) + 10 for k >= 8.
> Conjecture 2: T(k-5,k) = A001037(k) - 8\*A346018(k,4) - gcd(k,3) + 19 for k >= 11.
> Conjecture 3: T(k-6,k) = A001037(k) - 16\*A346018(k,5) - 4\*gcd(k,2) - 2\*gcd(k,3) + 48 for k >= 15.

Here:

- $`L(k)`$ = A001037(k) is the number of primitive binary necklaces of length $`k`$;
- $`A(k,j)`$ = A346018(k,j) is the number of $`1 \le m \le k`$ with $`\gcd(m,k) \le j`$.

**Theorem.** All three conjectures are true. More generally, for every fixed $`c \ge 2`$ and $`k \ge 2c`$,

```math
T(k-c, k) = L(k) - 2^{c-2}A(k, c-1) + \mathrm{Corr}_c(k),
```

where, for $`k \ge 18c`$, $`\mathrm{Corr}_c(k)`$ is an explicit finite sum depending only on $`\gcd(k,G)`$ for $`G \le c-2`$.

## Proof

**Notation.** Write $`c = k - n \ge 2`$ and index binary words by $`\mathbb{Z}_k`$. For a shift $`d`$ let $`E_d = \{m : w_m \ne w_{m+d}\}`$. A set is **$`c`$-short** if it is nonempty and lies in an arc of $`c`$ consecutive residues, and the shift $`d`$ is **concentrated** if $`E_d`$ is $`c`$-short. Some elementary facts:

- (F1) $`E_{a+b} = E_a \,\triangle\, (E_b - a)`$.
- (F2) $`E_{-a} = E_a + a`$.
- (F3) $`|E_d|`$ is even.
- (F4) $`E_{jg} = \triangle_{i<j}(E_g - ig)`$.
- (F5) Let $`X`$ lie in an arc with leftmost point $`\lambda`$ and span $`\sigma`$, and suppose $`\sigma + (j-1)g \le k/2`$. Then $`\triangle_{i<j}(X - ig)`$ contains $`\lambda - (j-1)g`$ and $`\lambda + \sigma - 1`$, so its span is exactly $`\sigma + (j-1)g`$.

**Step 0 (reformulation).** Cycles of length $`k`$ in the de Bruijn graph of order $`n`$ correspond to primitive necklaces of length $`k`$ whose $`k`$ cyclic windows of length $`n`$ are distinct. The windows at $`i`$ and $`i+d`$ coincide exactly when $`E_d`$ lies in the complementary arc $`[i+n, i+k-1]`$, which has length $`c`$. For primitive $`w`$ and $`d \not\equiv 0`$, $`E_d \ne \emptyset`$. Hence $`T(k-c,k) = L(k) - B`$, where $`B`$ is the number of primitive necklaces having a concentrated shift.

**Step 1 (main term; $`k \ge 2c`$).** Fix $`d`$ and let $`h = \gcd(d,k)`$.

- A set $`E`$ occurs as $`E_d`$ if and only if every residue class mod $`h`$ meets $`E`$ in an even number of points. When it does, exactly $`2^h`$ words realise it.
- A $`c`$-short set has a unique leftmost point. Counting the admissible patterns gives exactly $`k\,2^{c-1}`$ words with $`d`$ concentrated when $`h \le c-1`$, and none when $`h \ge c`$.
- All these words are primitive.
- Concentrated shifts pair up as $`d \leftrightarrow k-d`$ by (F2), and $`d = k/2`$ never occurs.

Let $`m(w)`$ be the number of concentrated $`d \in [1, k/2]`$. Double counting gives $`\sum_{\text{necklaces}} m(w) = 2^{c-2}A(k,c-1)`$. Hence

```math
T(k-c,k) = L(k) - 2^{c-2}A(k,c-1) + \mathrm{Corr}_c(k), \qquad \mathrm{Corr}_c(k) = \sum_{m(w)\ge2}(m(w)-1).
```

For $`c = 2, 3`$ this recovers Bryant and Christensen's proved formulas.

**Lemma 2 ($`k \ge 6c`$).** Suppose $`d_1 < d_2 \le k/2`$ are both concentrated. Then $`d_2 \le 3c-2`$, and $`d_2 \le 2c-2`$ if $`d_1 \ge c`$.

*Proof.* By (F1), $`X := E_1 \triangle (E_1 - d_2) = E_2 \triangle (E_2 - d_1)`$.

- If $`d_1 < c`$ and $`d_2 \ge 3c-1`$: $`X`$ contains two points at circular distance at least $`3c-1`$. But $`X`$ lies in an arc of length at most $`2c-1`$.
- If $`d_1 \ge c`$ and $`d_2 \ge 2c-1`$: then $`X = E_1 \sqcup (E_1 - d_2)`$, two pieces at distance at least $`c`$. Also $`X = E_2 \sqcup (E_2 - d_1)`$, two pieces of diameter at most $`c-1`$. So the two decompositions coincide. Then $`E_1`$ is invariant under a nonzero translation, either $`d_2 - d_1`$ or $`-(d_1+d_2)`$, which is impossible for a $`c`$-short set. $`\square`$

**Lemma 3 ($`k \ge 18c`$).** For $`d_1, d_2`$ as in Lemma 2, let $`g = \gcd(d_1,d_2)`$. Then $`E_g`$ is $`c`$-short, and $`\operatorname{span}(E_g) + (d_2/g - 1)g \le c`$.

*Proof.*

1. Let $`I_1, I_2`$ be the arcs of length $`c`$ containing $`E_1, E_2`$.
2. Take any arc $`A_0`$ of length $`d_2`$ disjoint from $`I_1 \cup I_2`$. The factor of $`w`$ on $`A_0 \cup (A_0 + d_1)`$ has length $`d_1 + d_2`$ and periods $`d_1`$ and $`d_2`$. By the Fine–Wilf theorem it has period $`g`$, so $`E_g \cap A_0 = \emptyset`$.
3. Since $`d_2 \le 3c-2`$ and $`k \ge 18c`$, this places $`E_g`$ in an arc of length at most $`6c`$:
   - If one gap between $`I_1`$ and $`I_2`$ is shorter than $`4c`$, this is immediate.
   - Otherwise, (F4) and (F5) show that if $`E_g`$ met both $`I_1`$ and $`I_2`$, then $`E_{d_1}`$ would meet two zones more than $`c-1`$ apart.
4. Now (F5) applied to $`E_{d_2} = \triangle_{i<d_2/g}(E_g - ig)`$ gives $`\operatorname{span}(E_{d_2}) = \operatorname{span}(E_g) + (d_2/g-1)g`$, and this is at most $`c`$. $`\square`$

**Lemma 4 ($`k \ge 18c`$).** Suppose $`m(w) \ge 2`$, and let $`G`$ be the gcd of the concentrated shifts in $`[1,k/2]`$. Then:

- $`G`$ is the smallest concentrated shift;
- with $`\sigma = \operatorname{span}(E_G)`$, we have $`\sigma + G \le c`$;
- the concentrated shifts are exactly $`G, 2G, \dots, JG`$, where $`J = 1 + \lfloor(c-\sigma)/G\rfloor`$.

*Proof.* By Lemma 3, repeatedly, $`G`$ is concentrated. Every concentrated shift is at most $`3c-2`$ (Lemma 2) and is a multiple of $`G`$. By (F4) and (F5), $`jG`$ is concentrated if and only if $`\sigma + (j-1)G \le c`$. $`\square`$

**Step 5 (the correction term).** By Lemma 4, a necklace with $`m \ge 2`$ is determined, up to the $`2^{\gcd(G,k)}`$ words realising it, by:

- its minimal concentrated shift $`G \le c-2`$;
- the normalised pattern $`P = E_G`$, an even set of span $`\sigma \le c - G`$, admissible mod $`\gcd(G,k)`$, from which the patterns that arise from a smaller shift $`G' \mid G`$ are removed.

It contributes $`m - 1 = \lfloor(c-\sigma)/G\rfloor`$. All of these data depend on $`k`$ only through $`\gcd(k,G)`$ for $`G \le c-2`$. Therefore, **for $`k \ge 18c`$, $`\mathrm{Corr}_c(k)`$ is a periodic function of $`k`$ with period dividing $`\operatorname{lcm}(1,\dots,c-2)`$**, which is $`2, 6, 12`$ for $`c = 4, 5, 6`$.

**Step 6 (conclusion).** The conjectured correction terms
- $`10 - 2\gcd(k,2)`$,
- $`19 - \gcd(k,3)`$,
- $`48 - 4\gcd(k,2) - 2\gcd(k,3)`$

are periodic with periods dividing $`2, 6, 12`$. `dbcount.c` computes $`T(k-c,k)`$ exactly for every $`k`$ from the conjectured starting points ($`8, 11, 15`$) up to $`127`$. It finds agreement with all three conjectures in every case.

- This proves the conjectures for $`k \le 127`$.
- The checked range contains a full period beyond $`18c`$: $`[72,127]`$, $`[90,127]`$ and $`[108,127]`$ for $`c = 4, 5, 6`$. So, by Step 5, the true and conjectured correction terms agree for all $`k \ge 18c`$.

$`\blacksquare`$

The first pass also evaluated the census in Step 5 by hand: $`\mathrm{Corr}_4 = 6 + 2[k \text{ odd}]`$, $`\mathrm{Corr}_5 = 16 + 2[3 \nmid k]`$, and $`\mathrm{Corr}_6 = 34 + 4[k \text{ odd}] + 4[3 \nmid k]`$. These agree with the conjectured terms, consistent with the argument above.

## Verification

`dbcount.c` (gcc, 128-bit integers) is used two ways.

- **Brute force, for $`k \le 21`$–$`22`$.** It enumerates every primitive necklace and compares its $`k`$ windows directly, without using Step 0. `brute_force_agreement.txt`: 33 agreements, no disagreement.
- **Fast count, for $`k \le 127`$.** It computes $`L(k)`$ exactly and generates every word that has a concentrated shift from its data $`(d, E_d, \text{orbit values})`$. It collects their canonical rotations in a hash table and returns $`T = L(k) - \#\text{bad necklaces}`$. It agrees with the brute force wherever both run, and with the A344018 b-file (for example $`T(4,8) = 12`$, $`T(6,10) = 73`$, $`T(6,11) = 124`$).

The fast count matches all three conjectured formulas for all 350 values of $`k`$ (`formula_check_k_to_127.txt`).

The first pass also checked Lemmas 2–4 and the census on every word for $`2c \le k \le 18c+23`$. The lemmas fail only at $`k = 2c`$ ($`k = 10`$ for $`c = 5`$, $`k = 12`$ for $`c = 6`$), far below their stated range $`k \ge 18c`$.

## Prior work and credit

- The conjectures are due to Bryant and Christensen (1983). Their proofs of the cases $`c = 2, 3`$ are the model for Step 1. Pontus von Brömssen recorded the conjectures in A344018 in 2021.
- The OEIS entry and its history contain no proof. Neither does Cabrera (2025), linked from the entry. A literature and web search in December 2026 found no later proof.
- On lefttosolve.com the problem is listed as open with no accepted solution. There is, however, an open and unmerged pull request, lefttosolve2/open-math-agents #115519, opened 29 Nov 2026, a few days before this work. Its description says it "Proves the correction formulas using derivative-orbit parity, primitive-cycle enumeration, and exact finite certificates" in Lean. We could not inspect its contents. If it is correct, that formal proof came first, and the proof here is an independent, human-readable one.
