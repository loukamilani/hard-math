# Ulam words: Conjecture 4 of arXiv:2410.01217 is true

Status: not peer reviewed, prepared with assistance from Claude (Anthropic). The proof was written by one pass. A second pass refereed it and checked the statement with its own program (`ulam_check.py`), which implements the definition directly.

**Source.** Adutwum, Clark, Emerson, A. Sheydvasser, A. Sheydvasser and Tougouma, "Distributions of Ulam words up to length 30", [arXiv:2410.01217](https://arxiv.org/abs/2410.01217). Published in INTEGERS 25 (2025), #A102, where the statement is Conjecture 4; it is Conjecture 4.1 in arXiv v2.

## Definitions and statement

The words $`0`$ and $`1`$ are Ulam. A word $`w \ne 0, 1`$ is Ulam if and only if there is exactly one pair of Ulam words $`u_1 \ne u_2`$ with $`w = u_1u_2`$ (concatenation). This definition is due to Bade, Cui, Labelle and Li.

> **Conjecture.** Let $`u`$ be a word of length $`n`$ of the form $`0^a1^{2^k}0^b`$ with $`a, b, k \ge 1`$. Then $`u`$ is Ulam if and only if $`n \equiv 1 \pmod{2^k}`$.

**Theorem.** The conjecture holds, and more generally for all $`a, b \ge 0`$ and $`k \ge 1`$.

## Proof

Write $`T(x,y) = [0^x1^y \text{ is Ulam}]`$ and $`A(a,c,b) = [0^a1^c0^b \text{ is Ulam}]`$. Exchanging the letters 0 and 1 preserves the Ulam property.

1. **One run.** $`0^m`$ is Ulam if and only if $`m = 1`$. The only split of $`0^m`$ into two Ulam pieces is $`0\,|\,0`$, and its pieces are equal.
2. **Two runs.** For $`x, y \ge 1`$, $`T(x,y) = 1`$ if and only if $`\binom{x+y-2}{x-1}`$ is odd, i.e. $`(x-1)\,\&\,(y-1) = 0`$. By step 1 the only candidate splits are $`0\,|\,0^{x-1}1^y`$, $`0^x1^{y-1}\,|\,1`$, and $`0\,|\,1`$ when $`x = y = 1`$. So $`T`$ satisfies Pascal's recurrence mod 2 with $`T(x,1) = T(1,y) = 1`$, and Lucas's theorem gives the bitwise form.
3. **Three runs.** For $`a, b, c \ge 1`$, the splits of $`0^a1^c0^b`$ into two Ulam pieces are exactly these (every other split has a piece $`0^p`$ with $`p \ge 2`$):
   - $`0\,|\,0^{a-1}1^c0^b`$, when $`a \ge 2`$ and $`A(a-1,c,b)`$;
   - $`0\,|\,1^c0^b`$, when $`a = 1`$ and $`T(c,b)`$;
   - $`0^a1^j\,|\,1^{c-j}0^b`$ for $`1 \le j \le c-1`$, when $`T(a,j)\,T(c-j,b) = 1`$;
   - $`0^a1^c\,|\,0`$, when $`b = 1`$ and $`T(a,c)`$;
   - $`0^a1^c0^{b-1}\,|\,0`$, when $`b \ge 2`$ and $`A(a,c,b-1)`$.
4. **The case $`c = C = 2^k`$.** Put $`\alpha_0 = (a-1) \bmod C`$ and $`\beta_0 = (b-1) \bmod C`$. Since $`j - 1 < C`$, step 2 gives:
   - $`T(a,j) = [\alpha_0\,\&\,(j-1) = 0]`$ and $`T(C-j,b) = [\beta_0\,\&\,(C-1-j) = 0]`$;
   - $`T(C,b) = [b \equiv 1]`$ and $`T(a,C) = [a \equiv 1] \pmod C`$.

   Let $`m = \#\{0 \le i \le C-2 : \alpha_0\,\&\,i = 0,\ \beta_0\,\&\,(C-2-i) = 0\}`$. By induction on $`a+b`$, with hypothesis $`A(\cdot, C, \cdot) = [a+b \equiv 1 \pmod C]`$, the number of valid splits is $`2\,[a+b \equiv 2 \pmod C] + m`$. This holds in all four cases $`a, b \ge 2`$; $`a = 1 < b`$; $`b = 1 < a`$; $`a = b = 1`$.
5. **Lemma.** $`m = 1`$ and $`\alpha_0 + \beta_0 \not\equiv 0 \pmod C`$ hold together if and only if $`\alpha_0 + \beta_0 = C - 1`$.
   - Substituting $`i + 1 = u\cdot 2^{\nu+1} + 2^\nu`$ writes $`m`$ as a sum over $`\nu`$ of powers of 2. The term for $`\nu`$ is nonzero only if $`2^\nu`$ divides both $`\alpha_0`$ and $`\beta_0`$ and their higher bits are disjoint.
   - Then $`m = 1`$ forces a single term with exponent 0, i.e. complementary higher bits.
   - The cases $`\nu \ge 1`$, and $`\nu = 0`$ with both $`\alpha_0, \beta_0`$ even or both odd, lead to a contradiction or to $`\alpha_0 + \beta_0 \equiv 0`$. This leaves $`\alpha_0 + \beta_0 = C - 1`$. The converse is direct.
6. **Conclusion.** The word is Ulam if and only if there is exactly one valid split. That holds if and only if $`a + b \not\equiv 2`$ and $`m = 1`$, which by the lemma means $`\alpha_0 + \beta_0 = C-1`$, i.e. $`a + b \equiv 1`$, i.e. $`n \equiv 1 \pmod{2^k}`$. The cases $`a = 0`$ or $`b = 0`$ follow from step 2. $`\blacksquare`$

## Checks

- `ulam_check.py` implements the definition directly, memoised on the word.
  - It reproduces $`\#U_2 = 2`$ and $`\#U_4 = 8`$ as listed in the paper; the full counts for lengths 1–12 are 2, 2, 4, 8, 12, 26, 36, 98, 124, 274, 512, 1018.
  - It confirms the theorem for $`k = 1, \dots, 5`$ and all $`a, b \ge 1`$ with $`n \le 140`$ (`ulam_check_output.txt`).
- `ulamproof_check.py` (first pass) checks the proof's ingredients separately: the one- and two-run formulas for $`x, y < 70`$, the lemma for all $`\alpha_0, \beta_0`$ with $`k \le 10`$, and the split-count formula (`ulamproof_check_output.txt`).

## Prior work

- The statement is still a conjecture in the INTEGERS version (published Nov 2025) and in arXiv v2 (July 2025).
- The citing paper found (Clément–Steinerberger, arXiv:2501.16285) concerns the integer Ulam sequence.
- arXiv:2211.14229 treats words with two isolated 1s.
- facebookresearch/atlas-lean formalises only the paper's proved results, and GitHub search found nothing else.
- One caveat: a co-author's 2025 Bates College honours thesis, *Patterns Among Ulam Words* (H. Clark), announces new results. We could not access its full text, so we cannot rule out that it contains this theorem.
