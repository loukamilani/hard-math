# Two OEIS conjectures from 2014: A242249 (Kotesovec) and A232434 (Meeussen)

Status: not peer reviewed, prepared with assistance from Claude (Anthropic). The proofs were written by one pass. A second pass refereed them and checked them with its own programs, `a242249_check.py` and `a232434_check.py`.

Both conjectures have been in the OEIS since 2014. A credit note: on lefttosolve.com, each has an open, unmerged Lean submission from 29–30 November 2026, made shortly before this work. We could not inspect their contents (details in each section). Our proofs are independent of them. For A242249 we prove more than was conjectured; for A232434 we prove a $`q`$-refinement.

---

## 1. A242249: colored rooted trees, $`d(k) \sim ke`$

### 1.1 Statement

A242249 is the square array $`A(n,k)`$ of rooted trees with $`n`$ nodes whose non-root nodes are colored with $`k`$ colors. Its COMMENTS section contains:

> Column k > 0 is asymptotic to c(k) \* d(k)^n / n^(3/2), where constants c(k) and d(k) are dependent only on k. Conjecture: d(k) ~ k \* exp(1). [...] - _Vaclav Kotesovec_, Aug 26 2014

**Theorem 1.** Let $`\rho_k`$ be the radius of convergence of the column generating function $`A(x) = \sum_n A(n,k)x^n`$, and $`d(k) = 1/\rho_k`$. For every $`k \ge 1`$,

```math
ke < d(k) \le ke\,\exp\Bigl(\frac{1}{2(ke-1)}\Bigr),
```

so $`d(k) \sim ke`$. More precisely, with $`\rho = \rho_k`$ and $`C = C(\rho)`$ as below,

```math
\tfrac12 e^{-1-2C} \le d(k) - ke \le \frac{e^{\rho-1}}{2(1-\rho)}, \qquad 0 < C \le \frac{\rho e^{\rho-1}}{2(1-\rho)},
```

and hence $`d(k) = ke + \frac{1}{2e} + O(1/k)`$.

### 1.2 Proof

1. Each subtree hanging from the root carries one of $`k`$ colors at its root, so Pólya's multiset construction gives $`A = x\exp\bigl(\sum_{i\ge1} kA(x^i)/i\bigr)`$. This is Critzer's product formula in the entry.
2. $`A(n,k) \le \mathrm{Cat}(n-1)k^{n-1}`$, so $`\rho > 0`$. For $`k \ge 2`$, colored paths give $`A(n,k) \ge k^{n-1}`$, so $`\rho \le 1/2`$. For $`k = 1`$, $`\rho \approx 0.338`$ (Otter). In all cases $`\rho < 1`$.
3. Put $`C(x) = \sum_{i\ge2} kA(x^i)/i`$ and $`h(x) = xe^{C(x)}`$. Since $`A(y)/y`$ has nonnegative coefficients, $`A(|x|^i) \le |x|^{i-2}A(|x|^2)`$. So $`C`$ and $`h`$ are analytic on $`|x| < \rho^{1/2}`$, a disc containing $`[0,\rho]`$. On $`|x| < \rho`$ we have $`A = he^{kA}`$.
4. *$`kA < 1`$ on $`[0,\rho)`$.* Differentiating gives $`A'(1-kA) = h'e^{kA}`$, and $`h' > 0`$ on $`[0,\rho]`$. If $`kA(x_1) = 1`$ for some $`x_1 < \rho`$, the left side vanishes there while the right side is positive. So $`A(\rho) = \lim_{x\uparrow\rho}A(x) \le 1/k`$.
5. *$`kA(\rho) = 1`$.* Suppose $`kA(\rho) < 1`$. Then $`F(x,y) = y - h(x)e^{ky}`$ has $`F_y = 1 - kA(\rho) \ne 0`$ at $`(\rho, A(\rho))`$. The analytic implicit function theorem continues $`A`$ analytically across $`\rho`$, which contradicts Pringsheim's theorem.
6. Evaluating $`A = he^{kA}`$ at $`\rho`$ gives $`1/k = \rho e^{C(\rho)}e`$, that is $`d(k) = ke^{1+C(\rho)}`$. Since $`C(\rho) > 0`$, $`d(k) > ke`$.
7. *First upper bound.* $`A(y)/y`$ is increasing, so $`A(\rho^i) \le \rho^{i-1}A(\rho) = \rho^{i-1}/k`$. Hence $`C(\rho) \le \sum_{i\ge2}\rho^{i-1}/i \le \rho/(2(1-\rho)) \le 1/(2(ke-1))`$, using $`\rho < 1/(ke)`$.
8. *Sharper bounds.* For $`i \ge 2`$, $`A(\rho^i) = \rho^i\exp(kA(\rho^i) + C(\rho^i)) \le \rho^ie^{\rho + C}`$. With $`k\rho = e^{-1-C}`$ this gives $`C \le \rho e^{\rho-1}/(2(1-\rho))`$. The bounds then follow:
   - Upper: $`d - ke = ke(e^C - 1) \le keCe^C = C/\rho \le e^{\rho-1}/(2(1-\rho))`$.
   - Lower: $`d - ke \ge keC \ge ke\cdot k\rho^2/2 = \tfrac12 e^{-1-2C}`$, using $`A(y) \ge y`$.

   As $`k \to \infty`$, both bounds tend to $`1/(2e)`$ with error $`O(\rho) = O(1/k)`$. $`\blacksquare`$

A formal expansion suggests the next term, $`(1/(3e^2) + 1/(8e^3))/k`$. It matches the numbers but is not proved here.

### 1.3 Checks (`a242249_check.py`)

- The column coefficients, computed by an Euler transform, reproduce the entry's table.
- Solving $`k\rho e^{1+C(\rho)} = 1`$ (steps 5–6) reproduces all 25 printed digits of Kotesovec's $`d(k)`$ for $`k = 1, 2, 3, 5, 10, 100`$.
- Every inequality of Theorem 1 holds in these cases.
- $`k(d - ke - 1/(2e))`$ is $`0.0535, 0.0521, 0.0517, 0.0515, 0.0514, 0.0513`$, approaching about $`0.0513`$.

### 1.4 Prior work

- The OEIS history has no proof (last edit Jun 2025), and Foissy (arXiv:1811.07572), linked from the entry, has no asymptotics.
- On lefttosolve.com the problem is listed as open, with no solution. Its Lean statement was merged on 29 Nov 2026. An open pull request (lefttosolve2/open-math-agents #111339, opened 29 Nov 2026) is a bare submission without a description; we could not inspect its contents.
- Nothing else turned up on GitHub or in a web search.
- The refined estimate $`d(k) = ke + 1/(2e) + O(1/k)`$ and the explicit bounds go beyond the conjecture.

---

## 2. A232434: a partition formula for the limit of reversed rows of A232433

### 2.1 Statement

A232433 is the triangle of coefficients of $`c_n(q) = n!\,[x^n]\,G(x,q)`$, where $`G' = G^2\,G(qx)`$ and $`G(0) = 1`$. A232434 (offset 1) is the limit of its rows read in reverse order: $`1, 2, 6, 14, 32, 68, 142, \dots`$. The entry contains:

> Conjecture: a(n) equals sum of f(lambda) over all partitions of n, where f is defined recursively as f({})=1; f(lambda)=binomial(i+j,j) f(mu)f(nu); with i and j the row and column of the box in the Young-Ferrers diagram of lambda such that i+j is maximized, and mu is lambda with the first i rows removed, and nu is lambda with the first j columns removed. See Math Overflow link. - _Wouter Meeussen_, Apr 07 2014

Meeussen's accompanying program sums over the partitions of $`n = 0, 1, 2, \dots`$ and lists the result from the first term. With the entry's offset 1, the intended statement is therefore $`a(D+1) = \sum_{\lambda\vdash D}f(\lambda)`$. Read literally with offset 1 it would give $`a(1) = 2`$, which is wrong.

**Theorem 2.** For every $`n \ge 1`$, with $`\delta_{n-1} = (n-1, n-2, \dots, 1)`$,

```math
c_n(q) = \sum_{\lambda\subseteq\delta_{n-1}} f(\lambda)\,q^{\binom n2 - |\lambda|}.
```

Here $`f`$ does not depend on which box maximising $`i+j`$ is chosen. Every partition of $`D`$ fits in $`\delta_{n-1}`$ once $`n \ge D+1`$, so

```math
a(D+1) = \sum_{\lambda\vdash D} f(\lambda) \qquad (D \ge 0),
```

which is Meeussen's conjecture.

### 2.2 Proof

1. **Increasing forests.** Let $`T`$ be the exponential generating function of increasing plane trees, each weighted by $`q^{\text{sum of depths}}`$, and $`\Phi = 1/(1-T)`$ that of increasing plane forests.
   - Removing the root, which has the smallest label, gives $`T' = \Phi(qx)`$.
   - Hence $`\Phi' = T'/(1-T)^2 = \Phi^2\Phi(qx)`$ and $`\Phi(0) = 1`$, so $`\Phi = G`$.
   - So $`c_n(q) = \sum_F L(F)\,q^{\mathrm{dsum}(F)}`$ over plane forests $`F`$ with $`n`$ nodes, where $`L(F)`$ is the number of increasing labelings and $`\mathrm{dsum}`$ the sum of node depths. Mendez (arXiv:1610.03602) gives this interpretation of A232433.
2. **Partitions and forests.** For $`\lambda \subseteq \delta_M`$, read the word
   ```math
   (\ \ )^{\lambda_M}\,(\ \ )^{\lambda_{M-1}-\lambda_M}\,(\ \cdots\ (\ \ )^{M-\lambda_1}\ \ )
   ```
   where each "$`(`$" is an up-step and each "$`)`$" a down-step.
   - It is a Dyck word because $`\lambda_i \le M+1-i`$. This gives a bijection between partitions in $`\delta_M`$ and plane forests $`F_M(\lambda)`$ with $`M+1`$ nodes; both are counted by $`\mathrm{Cat}(M+1)`$.
   - The up-step through row $`i`$ sits at height $`M+1-i-\lambda_i`$, so $`\mathrm{dsum}(F_M(\lambda)) = \binom{M+1}{2} - |\lambda|`$.
3. **$`L(F(\lambda)) = f(\lambda)`$.** This makes rigorous an observation in David Speyer's answer to MathOverflow question 132338.
   - Going from $`M`$ to $`M+1`$ wraps the word in an extra pair of parentheses, i.e. adds a root, which does not change $`L`$.
   - Take any box $`(i,j)`$ of $`\lambda`$ maximising $`i+j = s`$, and use $`M = s-1`$. Then $`\lambda_i = j`$, and the path returns to height 0 just before row $`i`$.
   - So the forest splits into $`F(\mu)`$ followed by $`F(\nu)`$, with $`j`$ and $`i`$ nodes. Increasing labelings of a disjoint union interleave freely, so $`L(F(\lambda)) = \binom{i+j}{i}L(F(\mu))L(F(\nu))`$, and $`L(F(\emptyset)) = 1`$.
   - By induction $`f(\lambda) = L(F(\lambda))`$ for every choice of the box, so $`f`$ is well defined.
4. Substituting steps 2 and 3 into step 1 gives Theorem 2. A partition $`\lambda \vdash D`$ satisfies $`i + \lambda_i \le D+1`$, so it lies in $`\delta_{n-1}`$ when $`n \ge D+1`$. $`\blacksquare`$

### 2.3 Checks (`a232434_check.py`)

- The script computes the rows of A232433 from $`G' = G^2G(qx)`$ for $`n \le 22`$; the reversed rows stabilise to the OEIS data.
- $`f`$ takes the same value for every choice of maximising box, for all partitions of $`D \le 21`$.
- $`\sum_{\lambda\vdash D}f(\lambda) = a(D+1)`$ for $`D = 0, \dots, 21`$.
- The first pass also checked the word, depth-sum and labeling identities for $`M \le 8`$, and the full identity of Theorem 2 for $`n \le 9`$.

### 2.4 Prior work

- MathOverflow 132338 (Fayers' question and Speyer's answer) and Mendez (2016) each contain one ingredient, but neither connects them to A232434. The OEIS history has no proof.
- On lefttosolve.com the problem is listed as open, with no solution; its Lean statement was merged on 30 Nov 2026.
- An open, unmerged pull request (lefttosolve2/open-math-agents #156557, opened 30 Nov 2026) states that it "Proves the full A232434 limiting-row identity". We could not inspect it. If it is correct, that Lean proof came first, and ours is an independent proof with the $`q`$-refinement of Theorem 2.
