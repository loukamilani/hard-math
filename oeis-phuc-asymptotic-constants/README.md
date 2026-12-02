# Twenty-five asymptotic-constant conjectures of Le Duy Phuc (OEIS, 27–28 Nov 2026)

Status: not peer reviewed, prepared with assistance from Claude (Anthropic). The proofs were written by one pass and refereed by a second pass, which re-derived every exact identity with its own programs: `nf_check.py`, `a109143_check.py`, `alg_check.py`, `three_check.py` and `a243412_count.py`.

On 27–28 November 2026 Le Duy Phuc added closed-form conjectures for asymptotic constants to many OEIS entries. Vaclav Kotesovec had computed these constants numerically years earlier. Each conjecture was found numerically and is labelled "Conjecture" in the entry. This note proves twenty-five of them:

| Entry | Generating function | Conjectured quantity | Section |
|---|---|---|---|
| [A109143](https://oeis.org/A109143) | cube root of the $`E_6`$ theta series | growth rate $`d`$ (new closed form for $`c`$ too) | 1 |
| [A198951](https://oeis.org/A198951) | $`A = (1+xA)(1+x^3A^3)`$ | $`c`$ | 2 |
| [A216490](https://oeis.org/A216490) | $`A = 1+xA^2+x^3A^5`$ | $`c`$ | 2 |
| [A198953](https://oeis.org/A198953) | $`A = (1+xA)(1+xA^3)`$ | $`c`$ | 2 |
| [A218250](https://oeis.org/A218250) | $`A = (1+xA)(1+x^2A)^2`$ | $`c`$ | 2 |
| [A218251](https://oeis.org/A218251) | $`A = (1+xA)^2(1+x^3A)`$ | $`c`$ | 2 |
| [A200074](https://oeis.org/A200074) | $`A = (1+xA^2)(1+x^2A)`$ | $`c`$ | 2 |
| [A200725](https://oeis.org/A200725) | $`A = (1+x^2)(1+xA^3)`$ | $`c`$ | 2 |
| [A200028](https://oeis.org/A200028) | $`A = 1+xA^3+2x^2A^2+x^3A`$ | $`c`$ | 2 |
| [A200029](https://oeis.org/A200029) | $`A = 1+xA^3+x^2A^2+x^3A`$ | $`c`$ | 2 |
| [A199874](https://oeis.org/A199874) | $`A = (1+xA^2)(1+x^2A^2)`$ | $`c`$ | 2 |
| [A200075](https://oeis.org/A200075) | $`A = (1+xA^2)(1+x^2A^3)`$ | $`c`$ | 2 |
| [A198888](https://oeis.org/A198888) | $`A = (1+xA)(1+x^3A^4)`$ | $`c`$ | 2 |
| [A212383](https://oeis.org/A212383) | $`A = 1+xA/(1-x^3A^3)`$ | $`c`$ | 2 |
| A216359, A216617, A216447, A200755, A200030, A200757, A243412, A122446 | algebraic, with negative coefficients or $`1/A`$ | $`c`$ | 3 |
| [A246455](https://oeis.org/A246455) | a sum of products of $`\sum_k\binom nk^2x^k`$ | $`c`$ | 4 |
| [A187925](https://oeis.org/A187925) | $`[x^n](1+x+x^2+x^3+x^4)^n`$ | $`c`$ | 5 |
| [A075514](https://oeis.org/A075514) | a binomial sum | $`c`$ | 6 |

Files in this folder:

- `README.md`: statements, proofs, checks and the prior-work search.
- `a109143_check.py` and `a109143_check_output.txt`: the A109143 check. It evaluates both closed forms to 120 digits and compares them with Kotesovec's printed digits. It confirms that the modular function $`t`$ takes the value $`-81`$ at $`\tau_0`$. It rebuilds the sequence as the exact cube root of the $`E_6`$ theta series and compares it with the OEIS b-files. Finally it compares the terms with the proved asymptotic formula. Run it as `python3 a109143_check.py b004007.txt b109143.txt`, where the two arguments are the OEIS b-files of A004007 and A109143.
- `certify_all.py` (with `algcert.py`) and `certify_all_output.txt`: exact certificates for every hypothesis of Lemma 3 in Section 3. Run it as `BFILES=<folder with the OEIS b-files> python3 certify_all.py`.
- `alg_check.py` and `alg_check_output.txt`: an independent second check of Section 3. Run it as `python3 alg_check.py <b-file folder>`.
- `a243412_count.py` and its output: a direct count of the paths in A243412, compared with the generating function of Section 3.4.
- `three_check.py` and `three_check_output.txt`: the checks for Sections 4–6. Run it as `python3 three_check.py <b-file folder>`.
- `nf_check.py` and `nf_check_output.txt`: the exact check for Section 2. For each entry it finds $`s`$ as an element of $`\mathbb{Q}(d)`$ by Euclid's algorithm over that field, then checks Phuc's identity exactly in $`\mathbb{Q}(d)`$ and numerically at Kotesovec's root.

---

## 1. A109143: the cube root of the $`E_6`$ theta series

### 1.1 Statement

The FORMULA section of A109143 (revision #18, Nov 28 2026) contains:

> a(n) ~ -(-1)^n \* c \* d^n / n^(4/3), where d = 68.1926041339304593440433078460708736926328270041397481947611089811133711468... and c = 0.241679782171000058724170446760823529819630243406508395073992160578... - _Vaclav Kotesovec_, Dec 11 2017

> Conjecture: d = exp((2\*Pi/sqrt(3)) \* Re(F(3/2))/F(-1/2)), where F(z) = Hypergeometric2F1(1/3, 2/3, 1, z) (agrees with all 80 digits above). - _Le Duy Phuc_, Nov 28 2026

The conjecture is true. The proof also gives $`c`$ in closed form.

**Theorem 1.** Let $`F(z) = {}_2F_1(\tfrac13,\tfrac23;1;z)`$, and put

```math
y_0 = \frac{\operatorname{Re} F(3/2)}{\sqrt3\,F(-1/2)} = 0.67200566412711566779\ldots, \qquad q_0 = -e^{-2\pi y_0}.
```

The two boundary values $`F(3/2 \pm i0)`$ are complex conjugates, so their real part is well defined. Let $`f(q) = \sum_n a(n) q^n`$, where $`a(n)`$ is A109143. Then $`f`$ is analytic in $`|q| < |q_0|`$, and $`q_0`$ is its only singularity on the circle $`|q| = |q_0|`$. Moreover

```math
a(n) = -(-1)^n\, c\, d^n\, n^{-4/3}\,\bigl(1 + O(1/n)\bigr), \qquad
d = e^{2\pi y_0} = \exp\!\Bigl(\frac{2\pi}{\sqrt3}\,\frac{\operatorname{Re}F(3/2)}{F(-1/2)}\Bigr), \qquad
c = \frac{(3/2)^{1/3}\, F(-1/2)^{5/3}}{3\,\Gamma(2/3)}.
```

### 1.2 Notation and classical facts

Write $`q = e^{2\pi i\tau}`$ with $`\tau`$ in the upper half-plane $`\mathbb{H}`$, and $`(q;q) = \prod_{n\ge1}(1-q^n)`$. Put

```math
B = \frac{(q;q)^9}{(q^3;q^3)^3}, \quad C = \frac{(q^3;q^3)^9}{(q;q)^3}, \quad \Theta = B + 81qC, \quad
t(\tau) = \frac{B}{qC} = \Bigl(\frac{\eta(\tau)}{\eta(3\tau)}\Bigr)^{12}, \quad X(\tau) = \frac{27}{t(\tau)+27}.
```

- **(F1)** $`\Theta`$ is the theta series of $`E_6`$ (A004007), so $`f = \Theta^{1/3}`$ with $`f(0) = 1`$. In the cubic theta functions $`a, b, c`$ of J. M. and P. B. Borwein, the gluing of $`A_2^3`$ into $`E_6`$ (Conway–Sloane, *SPLAG*, Ch. 4 §8.3) gives $`\Theta_{E_6} = a^3 + 2c^3`$. Then $`a^3 = b^3 + c^3`$ (Borwein–Borwein, Trans. AMS 323 (1991), eq. (2.3)) and the product formulas for $`b`$ and $`c`$ (Borwein–Borwein–Garvan, Trans. AMS 343 (1994)) give $`\Theta_{E_6} = b^3 + 3c^3 = B + 81qC`$. This is the first FORMULA line of A004007, and `a109143_check.py` confirms it against the A004007 b-file.
- **(F2)** $`t`$ is a Hauptmodul for $`\Gamma_0(3)`$: it is invariant, holomorphic and zero-free on $`\mathbb{H}`$, and it induces a bijection $`X_0(3) \to \mathbb{P}^1(\mathbb{C})`$ (Conway–Norton 1979, class 3B). So for $`w \ne 0`$ the solutions of $`t(\tau) = w`$ form one $`\Gamma_0(3)`$-orbit, and $`t - w`$ has a simple zero at each solution that is not an elliptic point. The elliptic points of $`\Gamma_0(3)`$ form one orbit, that of $`\rho = \tfrac12 + \tfrac{i}{2\sqrt3}`$ (Diamond–Shurman §3.7: $`\varepsilon_2 = 0`$, $`\varepsilon_3 = 1`$).
- **(F3)** Cubic inversion (Borwein–Borwein 1991; Berndt–Bhargava–Garvan, Trans. AMS 347 (1995) §2). For $`0 < x < 1`$, the point $`\tau = \tfrac{i}{\sqrt3}F(1-x)/F(x)`$ satisfies $`X(\tau) = x`$. Since $`F(1-x)/F(x)`$ maps $`(0,1)`$ onto $`(0,\infty)`$, the identity $`\tau F(X(\tau)) = \tfrac{i}{\sqrt3}F(1-X(\tau))`$ holds on the whole positive imaginary axis.
- **(F4)** (needed only for $`c`$.) On $`0 < q < 1`$ we have $`a(q) = F(c^3/a^3)`$ (Borwein–Borwein 1991, Thm 2.3(a)). By (F1), $`c^3/a^3 = X`$.
- **(F5)** (DLMF 15.8.10.) For $`0 < |x| < 1`$ with $`x \notin (-\infty,0]`$: $`F(1-x) = -\tfrac{\sqrt3}{2\pi}F(x)\operatorname{Log} x + E(x)`$, where $`E`$ is a power series with real coefficients and radius of convergence 1.
- **(F6)** (Flajolet–Sedgewick, *Analytic Combinatorics*, Thms VI.1 and VI.3.) If $`g`$ is $`\Delta`$-analytic at $`\zeta`$ and $`g = K(1-q/\zeta)^{1/3} + O(|1-q/\zeta|^{4/3})`$ there, then $`[q^n]g = K\zeta^{-n}n^{-4/3}/\Gamma(-\tfrac13)\,(1+O(1/n))`$.

### 1.3 Proof of Theorem 1

**Step 1 (zeros of $`\Theta`$).** In the unit disc $`\Theta = qC\,(t + 81)`$, and $`qC \ne 0`$ for $`0 < |q| < 1`$, while $`\Theta(0) = 1`$. So the zeros of $`\Theta`$ are the points $`e^{2\pi i\tau}`$ with $`t(\tau) = -81`$. By (F2) these $`\tau`$ form a single $`\Gamma_0(3)`$-orbit $`Z`$.

**Step 2 (a zero on $`\operatorname{Re}\tau = 1/2`$).** For $`\tau = \tfrac12 + iy`$ we have $`q = -e^{-2\pi y} \in (-1,0)`$, so $`t`$ is real, and $`t = q^{-1}(1 + O(q)) \to -\infty`$ as $`y \to \infty`$. At $`y = 0.6`$ put $`p = e^{-1.2\pi} \in (0.02305, 0.02306)`$. Then $`t = -R/p`$ with $`\log R = 12\log(1+p) + \varepsilon`$, where $`|\varepsilon| \le 12.02\,(p^2/(1-p) + p^3/(1-p^3)) < 0.007`$. So $`R < 1.33`$ and $`t(\tfrac12 + 0.6i) > -57.7 > -81`$. Let $`y_0`$ be the largest $`y \ge 0.6`$ with $`t(\tfrac12 + iy) = -81`$. It exists because this set is nonempty, closed and bounded above. Put $`\tau_0 = \tfrac12 + iy_0`$ and $`q_0 = e^{2\pi i\tau_0} = -e^{-2\pi y_0}`$. Then $`y_0 > 0.6`$, and $`t < -81`$ for all $`y > y_0`$.

**Step 3 ($`q_0`$ is the unique zero of least modulus, and it is simple).** Every point of $`Z`$ is $`\gamma\tau_0`$ with $`\gamma = \bigl(\begin{smallmatrix} a & b\\ c & d\end{smallmatrix}\bigr) \in \Gamma_0(3)`$. If $`c = 0`$, then $`\gamma\tau_0 = \tau_0 + b`$, which gives the same $`q`$. If $`c \ne 0`$, then $`|c| \ge 3`$, so $`\operatorname{Im}\gamma\tau_0 = y_0/|c\tau_0 + d|^2 \le 1/(9y_0) < y_0`$, because $`y_0 > 1/3`$. Since zeros are isolated, there is an $`R_1 \in (|q_0|, 1)`$ such that $`q_0`$ is the only zero of $`\Theta`$ in $`|q| < R_1`$. Every elliptic point has imaginary part at most $`1/(2\sqrt3) < y_0`$: for $`c = 3k \ne 0`$, $`|c\rho + d|^2 = (c/2 + d)^2 + c^2/12 \ge 1`$. So $`\tau_0`$ is not elliptic, $`t'(\tau_0) \ne 0`$ by (F2), and $`q_0`$ is a simple zero of $`\Theta`$.

**Step 4 (closed form for $`y_0`$).** Let $`P`$ be the path from $`i`$ horizontally to $`\tfrac12 + i`$, then vertically down to $`\tau_0`$. Where $`\operatorname{Im}\tau \ge 1`$, $`|q| \le e^{-2\pi} < 0.00187`$, which gives $`|t| > 523`$ and $`|X| < 0.055`$. On the vertical segment with $`y \in [y_0, 1]`$ we have $`t \le -81`$, so $`X \in [-\tfrac12, 0)`$. Hence $`X(P) \subset \{0 < |x| < 0.055\} \cup [-\tfrac12, 0)`$, and $`X \ne 0`$ on $`P`$. Along $`P`$ take $`F(X(\tau))`$ on its principal branch. Continue $`F(1 - X(\tau))`$ along $`P`$ by (F5) as $`-\tfrac{\sqrt3}{2\pi}F(X)\,\ell(\tau) + E(X)`$, where $`\ell`$ is the continuous logarithm of $`X`$ along $`P`$ that is real at $`\tau = i`$. The function $`G(\tau) = \tau F(X) - \tfrac{i}{\sqrt3}F(1-X)`$ vanishes on the imaginary axis near $`i`$ by (F3), so its continuation vanishes along all of $`P`$. At $`\tau_0`$ we have $`X = -\tfrac12`$ and $`\ell = -\log 2 + i(2k+1)\pi`$ for some integer $`k`$, so

```math
\tau_0\,F(-\tfrac12) = \frac{i}{\sqrt3}\Bigl[\frac{\sqrt3}{2\pi}F(-\tfrac12)\bigl(\log 2 - i(2k+1)\pi\bigr) + E(-\tfrac12)\Bigr].
```

Here $`F(-\tfrac12) > 0`$ (Euler's integral) and $`E(-\tfrac12)`$ is real. Taking imaginary parts,

```math
y_0 = \frac{\frac{\sqrt3}{2\pi}F(-\tfrac12)\log 2 + E(-\tfrac12)}{\sqrt3\,F(-\tfrac12)}.
```

By (F5) at $`x = -\tfrac12 \pm i0`$, the numerator equals $`\operatorname{Re}F(\tfrac32 \mp i0)`$. Hence $`y_0 = \operatorname{Re}F(3/2)/(\sqrt3 F(-1/2))`$. (The real parts give $`\operatorname{Re}\tau_0 = k + \tfrac12`$, which is consistent.)

**Step 5 (asymptotics).** In $`|q| < R_1`$ write $`\Theta = (1 - q/q_0)\Theta_1`$, where $`\Theta_1`$ is analytic and zero-free with $`\Theta_1(0) = 1`$, and let $`h = \Theta_1^{1/3}`$ with $`h(0) = 1`$. Then $`f = (1-q/q_0)^{1/3}h`$ continues $`f`$ to the slit disc $`\{|q| < R_1\} \setminus (-R_1, q_0]`$, which is a $`\Delta`$-domain at $`q_0`$. Also $`h(q_0) = (-q_0\Theta'(q_0))^{1/3} > 0`$, because $`\Theta > 0`$ on $`(q_0, 0]`$. By (F6), and since $`\Gamma(-\tfrac13) = -3\Gamma(\tfrac23)`$ and $`q_0^{-n} = (-1)^n d^n`$,

```math
a(n) = -(-1)^n\,\frac{(-q_0\Theta'(q_0))^{1/3}}{3\Gamma(2/3)}\,d^n\,n^{-4/3}\,(1+O(1/n)), \qquad d = e^{2\pi y_0}.
```

With Step 4, this proves Phuc's conjecture together with Kotesovec's asymptotic form.

**Step 6 ($`c`$ in closed form).** By (F1) and (F4), $`\Theta = a^3(1 + 2X)`$ and $`a = F(X)`$ on the imaginary axis. Both identities continue along $`P`$. Let $`\tilde F`$ be the branch of $`F(1-x)`$ obtained in Step 4; it differs from $`F(1-x)`$ by a multiple of $`F(x)`$. By Abel's identity and (F5), the Wronskian $`F(x)\tfrac{d}{dx}\tilde F(1-x) - F'(x)\tilde F(1-x)`$ equals $`-\tfrac{\sqrt3}{2\pi}\cdot\tfrac{1}{x(1-x)}`$. Differentiating $`\tau = \tfrac{i}{\sqrt3}\tilde F(1-X)/F(X)`$ then gives $`q\,dX/dq = X(1-X)F(X)^2`$. At $`q_0`$ we have $`1 + 2X = 0`$ and $`X = -\tfrac12`$, so

```math
\Theta'(q_0) = 2F(-\tfrac12)^3 X'(q_0) = -\tfrac32\,F(-\tfrac12)^5/q_0,
\qquad
c = \frac{(3/2)^{1/3}F(-1/2)^{5/3}}{3\Gamma(2/3)}. \qquad\blacksquare
```

### 1.4 Checks (`a109143_check_output.txt`)

- $`d`$ from the closed form, at 120 digits, agrees with Kotesovec's 80 printed digits. The difference is $`3.8\cdot10^{-74}`$, which is truncation of the printed value.
- $`c`$ from the closed form, $`0.2416797821710000587241704467608235298196302434065083950739921605780\ldots`$, agrees with all 66 printed digits.
- $`t(\tfrac12 + iy_0) = -81`$ to working precision, computed directly from the eta product.
- $`B + 81qC`$ equals the A004007 b-file for $`n \le 541`$, and its exact cube root equals the A109143 b-file for $`n = 0, \dots, 540`$.
- $`a(n)`$ divided by the asymptotic formula is $`1.0203, 1.00199, 1.00066, 1.00037`$ at $`n = 10, 100, 300, 540`$. Moreover $`n`$ times the relative error tends to about $`0.198`$, as a $`1 + \kappa/n`$ correction predicts.

---

## 2. Thirteen entries defined by $`A = G(x, A)`$

### 2.1 Statements

Each of these entries has a FORMULA line by Kotesovec (2013) of the form "a(n) ~ c\*d^n/n^(3/2)" or "a(n) ~ c\*d^n/(sqrt(Pi)\*n^(3/2))". In it, $`d`$ is a stated root of an explicit polynomial $`K(d)`$ and $`c`$ is a decimal. Each also has a line "Conjecture: in the asymptotic formula above, c = … - _Le Duy Phuc_, Nov 27 2026". The conjectured values, copied from the entries:

| Entry | $`K(d)`$ | Phuc's conjecture |
|---|---|---|
| A198951 | $`27d^3-112d^2+180d-324`$ | $`c = \sqrt{(7859d^2-17343d+41715)/(54621\pi)}`$ |
| A216490 | $`256d^3-1573d^2+2142d-3125`$ | $`c = \sqrt{(432656d^2-1205333d+1584375)/(16443304\pi)}`$ |
| A198953 (with $`\sqrt\pi`$) | $`4d^5-72d^4+324d^3-108d^2+108d-27`$ | $`c = \sqrt{(-1064d^4+7944d^3+34884d^2+27351d-31806)/1147500}`$ |
| A218250 | $`4d^5-8d^4-16d^3-11d^2+12d-4`$ | $`c = \sqrt{(28256d^4+222036d^3-23711d^2-82292d+25932)/\pi}\,/860`$ |
| A218251 | $`d^7-20d^5+12d^4-8d^3-12d^2+4`$ | $`c = \sqrt{(206752d^6-909307d^5+847812d^4-1251664d^3-1889808d^2+133160d+415908)/\pi}\,/2482`$ |
| A200074 | $`d^7-20d^5-12d^4-8d^3+12d^2-4`$ | $`c = \sqrt{(-21186d^6-63456d^5+660222d^4+649767d^3-66884d^2+583935d+21800)/\pi}\,/2482`$ |
| A200725 | $`4d^7-27d^6-81d^4-81d^2-27`$ | $`c = \sqrt{(-52d^5+351d^4+28d^3+864d^2+513)/\pi}\,/12`$ |
| A200028 | $`4d^6-27d^5-36d^4-8d^3+4d+4`$ | $`c = \sqrt{(272856d^5-2044146d^4-902664d^3-138236d^2-129057d+357804)/\pi}\,/538`$ |
| A200029 | $`4d^9-27d^8-18d^7-11d^6+14d^4+10d^3-3`$ | $`c = \sqrt{P(d)/(120870152\pi)}`$ with $`P`$ as in the entry |
| A199874 | $`31d^5-148d^4-68d^3-92d^2+64d-16`$ | $`c = r/\sqrt\pi`$, $`r`$ the positive root of $`10589104r^{10}-9222768r^8+870944r^6-46589r^4+772r^2-4`$ |
| A200075 (with $`\sqrt\pi`$) | $`256d^4-1301d^3-1028d^2-1188d-108`$ | $`c = r`$, $`r`$ the positive root of $`569901056r^8-272097840r^6+11581968r^4-129420r^2-135`$ |
| A198888 (with $`\sqrt\pi`$) | $`283d^5-1424d^4+2880d^3-5632d^2+768d-256`$ | $`c = \sqrt{P(d)/2045413182336}`$ with $`P`$ as in the entry |
| A212383 | $`27d^6-108d^5+162d^4-162d^3-189d^2+18d+23`$ | $`c = \sqrt{(19710d^5-87423d^4+161569d^3-193999d^2-52224d+29371)/(128744\pi)}`$ |

"With $`\sqrt\pi`$" marks the entries whose asymptotic formula has $`\sqrt\pi`$ in the denominator. For A200075 the polynomial $`K`$ is the quartic that Kotesovec's FORMULA line names; his radical expression for $`d`$ is its root.

**Theorem 2.** All thirteen conjectures in the table are true.

### 2.2 The tool

**Lemma (Flajolet–Sedgewick, *Analytic Combinatorics*, Def. VII.4 and Thm VII.3).** Let $`y(z) = G(z, y(z))`$ with $`y(0) = 0`$. Suppose:

- $`G(z,w) = \sum g_{m,n}z^mw^n`$ is analytic in $`|z| < R`$, $`|w| < S`$;
- $`g_{m,n} \ge 0`$, $`g_{0,0} = 0`$, $`g_{0,1} \ne 1`$, and $`g_{m,n} > 0`$ for some $`m`$ and some $`n \ge 2`$;
- there are $`0 < r < R`$ and $`0 < s < S`$ with $`G(r,s) = s`$ and $`G_w(r,s) = 1`$.

Then $`y`$ has radius of convergence $`r`$ and a square-root singularity there. If $`y`$ is aperiodic, $`r`$ is its only dominant singularity, and

```math
[z^n]\,y = \sqrt{\frac{r\,G_z(r,s)}{2\pi\,G_{ww}(r,s)}}\;r^{-n}n^{-3/2}\bigl(1 + O(1/n)\bigr).
```

The positive solution $`(r,s)`$ is unique. For fixed $`x > 0`$ the function $`\varphi_x(w) = G(x,w) - w`$ is convex on $`w \ge 0`$, and it is strictly increasing in $`x`$ when $`w > 0`$. A positive solution means that $`\min_{w\ge0}\varphi_r = 0`$, attained at $`w = s`$. Two such solutions with $`r < r'`$ would give $`\varphi_{r'}(s') = 0`$ while $`\varphi_{r'}(s') > \varphi_r(s') \ge 0`$, a contradiction. Equal $`r`$ with different $`s`$ is impossible, because then $`\varphi_r`$ would vanish on the whole interval between them; a power series in $`w`$ with a $`w^n`$ term ($`n \ge 2`$) is not linear there.

**Reduction.** In every entry, $`A = G(x, A)`$ where $`G`$ has nonnegative coefficients and $`G(0,A) \equiv 1`$. Put $`y = A - 1`$ and $`\tilde G(z,w) = G(z, 1+w) - 1`$. Then:

- $`\tilde g_{0,0} = 0`$ and $`\tilde g_{0,1} = \partial_A G(0,1) = 0`$;
- a $`w^2`$ term occurs;
- $`y`$ is aperiodic, because $`a(1), a(2) > 0`$ in every entry.

The characteristic system of $`\tilde G`$ at $`(r, s-1)`$ reads $`G(r,s) = s`$ and $`G_A(r,s) = 1`$. Also $`\tilde G_z = G_x`$ and $`\tilde G_{ww} = G_{AA}`$. So every solution of this system with $`r > 0`$ and $`s > 1`$ gives

```math
a(n) \sim c_{\mathrm{FS}}\,d^n n^{-3/2}, \qquad d = 1/r, \qquad \pi c_{\mathrm{FS}}^2 = T := \frac{r\,G_x(r,s)}{2\,G_{AA}(r,s)}.
```

For entries without $`\sqrt\pi`$, Kotesovec's $`c`$ equals $`c_{\mathrm{FS}}`$, so $`\pi c^2 = T`$. For entries with $`\sqrt\pi`$, his $`c`$ equals $`\sqrt\pi\,c_{\mathrm{FS}}`$, so $`c^2 = T`$. In both cases each of Phuc's conjectures states that $`T`$ equals an explicit element of $`\mathbb{Q}(d)`$. For A199874 and A200075 it instead states that $`T`$ is the positive root of an explicit polynomial.

For A212383, $`\tilde G(z,w) = \sum_{j\ge0}(z(1+w))^{3j+1}`$ is analytic only where $`|z|(1+|w|) < 1`$. At the solution, $`rs = 0.6481\ldots < 1`$, so a product domain $`|z| < R`$, $`|w| < S`$ with $`r < R`$, $`s - 1 < S`$ and $`R(1+S) < 1`$ exists, and the Lemma applies.

### 2.3 Proof of Theorem 2 (exact certificates)

Fix an entry, and let $`K`$ be its polynomial. `nf_check.py` does the following.

1. It checks that $`K`$ is irreducible over $`\mathbb{Q}`$, and works in the field $`\mathbb{Q}(d) = \mathbb{Q}[d]/(K)`$.
2. It forms the numerators $`f_1(s)`$ and $`f_2(s)`$ of $`G(1/d,s) - s`$ and $`G_A(1/d,s) - 1`$, polynomials in $`s`$ over $`\mathbb{Q}(d)`$. It runs Euclid's algorithm on them over $`\mathbb{Q}(d)`$. In every entry the gcd is linear, so the common root $`s = S(d)`$ is an explicit element of $`\mathbb{Q}(d)`$. Thus $`(1/d, S(d))`$ solves the characteristic system, as an identity in $`\mathbb{Q}(d)`$, for every root of $`K`$.
3. It computes $`T = r\,G_x/(2G_{AA})`$ at $`(1/d, S(d))`$ as an element of $`\mathbb{Q}(d)`$, and checks exactly that $`T`$ equals Phuc's expression. For A199874 and A200075 it checks instead that $`T`$ is a root of Phuc's polynomial (in the variable $`u = r^2`$).
4. At Kotesovec's numerical root $`d`$ it evaluates $`S(d)`$ and confirms $`S(d) > 1`$. By uniqueness this makes $`(1/d, S(d) - 1)`$ the positive solution, so $`1/d`$ is the radius of convergence of $`A`$. It then confirms that $`c`$ (from $`T`$) matches every digit Kotesovec printed.

For A199874 and A200075 there is one more step. Phuc's polynomial in $`u`$ has exactly one positive root, so $`u = T`$ is that root. Phuc's $`r`$ is then $`\sqrt T`$, which is $`\sqrt\pi\,c`$ for A199874 and $`c`$ for A200075.

Steps 1–4 together prove each conjecture. $`\blacksquare`$

The values found (every printed digit of Kotesovec's $`c`$ matches; full output in `nf_check_output.txt`):

| Entry | $`d`$ | $`s = A(1/d)`$ | $`c`$ |
|---|---|---|---|
| A198951 | 3.23407602060970245… | 2.05371661843659… | 0.62869819544237572846… |
| A216490 | 4.95277459208349601… | 1.67470889010644… | 0.34721097609347552952… |
| A198953 | 10.5255382776611313… | 1.62287901240921… | 0.53213768596046568122… |
| A218250 | 3.36196306129626930… | 3.59867755968746… | 2.22746024288539253119… |
| A218251 | 4.21429839439676340… | 3.82363179949014… | 2.16425388387062834946… |
| A200074 | 4.77053998540509708… | 2.01329920190650… | 0.61289286018892739737… |
| A200725 | 7.15350295650571789… | 1.52931255919506… | 0.26300783791885411389… |
| A200028 | 7.91822991494346287… | 1.54097751286329… | 0.28373924940002638098… |
| A200029 | 7.40643631692299994… | 1.52494984557992… | 0.26820846133047091442… |
| A199874 | 5.28245622984336150… | 1.84334378476131… | 0.49559010377906722118… |
| A200075 | 5.89828930084513611… | 1.67343589918758… | 0.65694785904462400926… |
| A198888 | 3.68636787804764363… | 1.78480519891731… | 0.73361916425726935915… |
| A212383 | 2.91702044975529853… | 1.89073453322259… | 0.41502850925545148164… |

For A212383, Kotesovec (2014, [Asymptotic of subsequences of A212382](https://oeis.org/A212382/a212382.pdf)) had already proved the asymptotic form for this family, with $`c`$ expressed through the solution of the characteristic system. What is new for that entry is only the reduction of $`c`$ to Phuc's polynomial in $`d`$.

---

## 3. Eight more algebraic entries: a fold-point lemma

These eight entries have algebraic generating functions whose defining equation has negative coefficients or a $`1/A`$ term, so the lemma of Section 2.2 does not apply verbatim. Here $`P(x,y)`$ is a polynomial with $`P(x, A(x)) = 0`$, obtained from the entry's equation by clearing a denominator that is invertible near $`x = 0`$.

### 3.1 Statements

| Entry | Definition | $`P(x,y)`$ | Phuc's conjecture |
|---|---|---|---|
| [A216359](https://oeis.org/A216359) | $`A = (1+xA^2)(1+x/A)`$ | $`y^2-(1+xy^2)(y+x)`$ | $`c = \sqrt{5092d^6-160521d^5-135130d^4+3253293d^3+2758068d^2+574519d-2059844}\,/2482`$ (with $`\sqrt\pi`$) |
| [A216617](https://oeis.org/A216617) | $`A = (1+x(1-x)A^2)(1+x^2A)`$ | $`(1+x(1-x)y^2)(1+x^2y)-y`$ | $`c = \sqrt{(-245714d^5+1043860d^4+876655d^3-2748766d^2-796064d-87424)/\pi}\,/5238`$ |
| [A216447](https://oeis.org/A216447) | $`A = (1+x(1-x)A^2)(1+x^2A^2)`$ | $`(1+x(1-x)y^2)(1+x^2y^2)-y`$ | $`c = r/\sqrt\pi`$, $`r`$ the positive root of $`1739968r^{10}+1737337r^8-886816r^6-807296r^4+165888r^2-12288`$ |
| [A200755](https://oeis.org/A200755) | $`A = 1+xA^3-x^2A^2`$ | $`1+xy^3-x^2y^2-y`$ | $`c = \sqrt{(4308d^3-29335d^2+21720d+708)/(29768\pi)}`$ |
| [A200030](https://oeis.org/A200030) | $`A = 1+xA^3-2x^2A^2+x^3A`$ | $`1+xy^3-2x^2y^2+x^3y-y`$ | $`c = \sqrt{(322008d^5-1774578d^4+322056d^3+2218316d^2-80673d-219564)/\pi}\,/1510`$ |
| [A200757](https://oeis.org/A200757) | $`F = x+(x+F)^2/(1-x-F)-F^2/(1-F)`$ (FORMULA line) | numerator of the difference | $`c = \sqrt{(105d^2-758d-815)/\pi}\,/37`$ |
| [A243412](https://oeis.org/A243412) | Dyck paths avoiding $`UDUUDU`$ | $`(y-1-xy^2)(1+x^2(1+x)y)+x^4y^3`$ (Section 3.4) | $`c = \sqrt{(-53215d^7+156201d^6+244495d^5-710022d^4+2291552d^3-713591d^2-120576d+610566)/(5339912\pi)}`$ |
| [A122446](https://oeis.org/A122446) | $`A = 1+xA^2+2x^2(A^2-A)`$ | $`1+xy^2+2x^2(y^2-y)-y`$ | $`c = r`$, $`r`$ the positive root of $`5184r^8-320r^6-2032r^4-944r^2-59`$ (with $`\sqrt\pi`$) |

In each entry $`d`$ is the root of Kotesovec's polynomial $`K(d)`$ printed there. All the conjectures were posted on Nov 27 2026.

For A122446, Kotesovec's own FORMULA line (updated Mar 18 2024) already states that $`c`$ is the positive root of the same polynomial, without proof. Phuc's line repeats that value as a conjecture. Since the generating function is explicit, $`A = (1+2x^2-\sqrt{1-4x-4x^2+4x^4})/(2x(1+2x))`$, the proof below is routine for that entry.

**Theorem 3.** All eight conjectures are true.

### 3.2 The fold-point lemma

**Lemma 3.** Let $`P \in \mathbb{Q}[x,y]`$ and $`A \in \mathbb{Q}[[x]]`$ with $`P(x, A) = 0`$, $`A(0) = a_0`$, $`P_y(0, a_0) \ne 0`$ and $`a_1 = A'(0) > 0`$. Let $`Z`$ be the zero set of $`\operatorname{lc}_y(P)\cdot\operatorname{disc}_y(P)`$. Suppose $`x_0 > 0`$ and $`s > a_0`$ satisfy:

- (i) $`P(x_0,s) = P_y(x_0,s) = 0`$, $`P_x(x_0,s) \ne 0`$ and $`P_{yy}(x_0,s) \ne 0`$;
- (ii) $`Z \cap \{0 < |x| \le x_0\} = \{x_0\}`$;
- (iii) $`P(x,a_0) \ne 0`$ for $`0 < x \le x_0`$, $`P(x,s) \ne 0`$ for $`0 \le x < x_0`$, and $`P(x_0,y) \ne 0`$ for $`a_0 \le y < s`$.

Then $`T := x_0P_x(x_0,s)/(2P_{yy}(x_0,s)) > 0`$, the radius of convergence of $`A`$ is $`x_0`$, and

```math
[x^n]A = \sqrt{T/\pi}\;x_0^{-n}\,n^{-3/2}\bigl(1 + O(1/n)\bigr).
```

*Proof.*

1. *Continuation.* Let $`\zeta \notin Z`$, $`\zeta \ne 0`$. Near $`\zeta`$ the roots of $`P(x,\cdot)`$ are given by $`\deg_y P`$ analytic functions that are pairwise distinct at every point of a disc $`B`$ around $`\zeta`$. Wherever $`A`$ is defined on the connected set $`B \cap \{|x| < R\}`$, it is a continuous root, so it equals one of these functions and continues across $`\zeta`$. By (ii), therefore, the radius of convergence is at least $`x_0`$, and $`A`$ continues analytically across every point of $`|x| = x_0`$ except possibly $`x_0`$.
2. *The real segment.* $`A`$ is real on $`[0,x_0)`$, and $`A > a_0`$ just to the right of 0 because $`a_1 > 0`$. By (iii), $`A \ne a_0`$ on $`(0,x_0)`$ and $`A \ne s`$ on $`[0,x_0)`$. So $`a_0 < A(x) < s`$ on $`(0,x_0)`$. Every limit point $`L`$ of $`A(x)`$ as $`x \uparrow x_0`$ lies in $`[a_0,s]`$ and satisfies $`P(x_0,L) = 0`$, so $`L = s`$ by (iii).
3. *$`x_0`$ is singular.* If $`A`$ were analytic at $`x_0`$, then $`A(x_0) = s`$, and $`P_x + P_yA' = 0`$ would give $`P_x(x_0,s) = 0`$, contradicting (i).
4. *Local form.* By (i), $`s`$ is a double root of $`P(x_0,\cdot)`$. By the Weierstrass preparation theorem, the two roots near $`s`$ are $`s \pm 2\sqrt{T}\,Z + O(Z^2)`$, where $`Z = \sqrt{1-x/x_0}`$; this uses $`P_x(x_0,s) \ne 0`$. If $`T < 0`$, both roots would be non-real for real $`x < x_0`$ near $`x_0`$, while $`A`$ is a real root tending to $`s`$; so $`T > 0`$. On the connected set $`\{|x-x_0| < \varepsilon,\ |x| < x_0\}`$, $`A`$ stays near $`s`$ and so equals one branch throughout. Since $`A < s`$ on the real segment, $`A = s - 2\sqrt{T}\,Z + O(Z^2)`$ on a slit disc at $`x_0`$.
5. *Transfer.* By steps 1 and 4, $`A`$ is $`\Delta`$-analytic at $`x_0`$. Flajolet–Sedgewick Thms VI.1 and VI.4, with $`\Gamma(-\tfrac12) = -2\sqrt\pi`$, give the stated asymptotics. $`\blacksquare`$

So with $`d = 1/x_0`$: if Kotesovec's formula is $`c\,d^n/n^{3/2}`$, then $`\pi c^2 = T`$; if it is $`c\,d^n/(\sqrt\pi\,n^{3/2})`$, then $`c^2 = T`$.

### 3.3 Proof of Theorem 3 (exact certificates)

`certify_all.py` (with its library `algcert.py`) checks every hypothesis of Lemma 3 exactly for each entry. Its output is `certify_all_output.txt`. The checks are:

- **(E1)** $`K`$ is irreducible. Euclid's algorithm over $`\mathbb{Q}(d)`$ on $`P(1/d,y)`$ and $`P_y(1/d,y)`$ gives a linear gcd, so $`s = S(d) \in \mathbb{Q}(d)`$. $`P_x`$ and $`P_{yy}`$ at $`(1/d, S(d))`$ are nonzero.
- **(E2)** $`T \in \mathbb{Q}(d)`$ equals Phuc's expression exactly. For A216447 and A122446, Phuc's polynomial in $`u = r^2`$ vanishes at $`u = T`$ and has exactly one positive root.
- **(E3)** $`\operatorname{lc}_y(P)\operatorname{disc}_y(P)`$ is factored, and its roots get exact isolating rectangles. Every nonzero root other than $`x_0`$ has modulus greater than $`x_0`$, and $`\operatorname{lc}_y(P)(x_0) \ne 0`$. This is hypothesis (ii).
- **(I)** Kotesovec's root $`d_0`$ is isolated exactly. $`s = S(d_0)`$ is matched to a unique real root of its minimal polynomial by rational interval arithmetic.
- **(B1–B3)** Hypothesis (iii), by exact real-root isolation, resultants, and rational interval enclosures that exclude spurious candidates.
- **(T)** $`a_1 > 0`$, and the series coefficients equal the b-file. For A216359, A216617, A243412 and A122446 this covers 1001 terms.

All checks pass for all eight entries. As a second, independent pass, `alg_check.py` recomputes $`s`$ and $`T`$ in $`\mathbb{Q}(d)`$ with its own code. It re-checks (ii) and (iii) by high-precision numerical root-finding: the nearest other zero of $`\operatorname{lc}\cdot\operatorname{disc}`$ lies at least 13% beyond $`x_0`$ in every case. It also checks every printed digit of $`c`$ and 150 terms against the b-files. Output: `alg_check_output.txt`. $`\blacksquare`$

| Entry | $`d`$ | $`s = A(1/d)`$ | $`c`$ |
|---|---|---|---|
| A216359 | 4.77053998540509708… | 2.36951367232829409… | 1.27852844884923435863… |
| A216617 | 3.87819070529141310… | 2.02865548708301980… | 0.56162803331664280799… |
| A216447 | 4.54477579… | 1.81833701892620846… | 0.44885366505052947294… |
| A200755 | 5.99115110767431648… | 1.46990276021251865… | 0.21456630795652215366… |
| A200030 | 5.04628569865058488… | 1.43074754726735077… | 0.17355943776913849291… |
| A200757 | 8.22469154097785606… | 0.31110781746598189… | 0.11149743370995366254… |
| A243412 | 3.88215902686285067… | 2.02681819267844669… | 0.56162811676670317653… |
| A122446 | 4.79753651416016555… | 1.84010461382500119… | 0.90821488202041761938… |

For A200757, the entry defines the sequence combinatorially; the theorem is proved for the generating function in its FORMULA line, whose series agrees with the b-file. For A216359, $`P`$ is the entry's equation multiplied by $`A`$.

### 3.4 The generating function of A243412

A243412 counts Dyck paths avoiding the factor $`p = UDUUDU`$; the entry gives no generating function. Let $`x`$ mark up-steps. By the Goulden–Jackson cluster method, $`\sum_w 0^{\mathrm{occ}(w)} = \sum_{(w,M)}(-1)^{|M|}`$. The sum on the right runs over Dyck words $`w`$ with a set $`M`$ of marked occurrences of $`p`$. Each pair decomposes uniquely into single letters and clusters.

- **Clusters.** The periods of $`p`$ are exactly 3 and 5. So a cluster with $`j`$ copies is $`p`$ followed by $`j-1`$ extensions, each $`UDU`$ (shift 3) or $`DUUDU`$ (shift 5).
  - Its weight is $`(-1)^jx^4(x^2+x^3)^{j-1}`$.
  - Its height change is $`j+1`$.
  - It never goes below its starting level: $`p`$ has relative heights $`1,0,1,2,1,2`$, and each extension starts at height $`h \ge 2`$ and dips at most to $`h-1`$.
- **Dyck condition.** Hence $`w`$ is a Dyck word exactly when the sequence of super-steps ($`U`$: $`+1`$, $`D`$: $`-1`$, a $`j`$-cluster: $`+(j+1)`$) is a Łukasiewicz excursion.
- **Equation.** The first-step decomposition of Łukasiewicz excursions gives

  ```math
  L = 1 + xL^2 + \sum_{j\ge1}(-1)^jx^4(x^2+x^3)^{j-1}L^{j+2} = 1 + xL^2 - \frac{x^4L^3}{1+x^2(1+x)L}.
  ```

  Clearing the denominator gives the $`P`$ in the table.

`a243412_count.py` confirms the result independently. A height × automaton dynamic programme counting the paths directly agrees with the series of $`P`$ for $`n \le 40`$. `certify_all.py` also matches the b-file for $`n \le 1000`$.

---

## 4. A246455

**Statement** (revision #17). Kotesovec: $`a(n) \sim c\,d^n/n`$, with $`d^4 - 10d^3 + 19d^2 - 10d + 1 = 0`$, $`d = 7.6985322344546991\ldots`$. Phuc (Nov 27 2026): $`c = \sqrt{d^3-5d^2+d}/(8\pi)`$.

**Theorem 4.** Let $`q(x) = 1 - 6x - x^2 - 6x^3 + x^4`$. Then

```math
A(x) = q^{-1/2}\,{}_2F_1\!\Bigl(\tfrac14,\tfrac34;1;\frac{128x^4}{q^2}\Bigr) = \sum_{m\ge0}\binom{4m}{2m}\binom{2m}{m}2^m\,x^{4m}q^{-2m-1/2},
```

and $`a(n) = c\,d^n n^{-1}(1 + O(\log n/n))`$ with $`c = d/(2^{9/4}\pi)`$, which equals Phuc's value.

*Proof.*

1. *Closed form.* With $`S_n(t) = \sum_k\binom nk^2t^k = (1-t)^nP_n\bigl(\tfrac{1+t}{1-t}\bigr)`$, the defining generating function is $`(1-2x)^{-1}\sum_n w^nP_n(\alpha)P_n(\beta)`$. Here $`P_n`$ is the Legendre polynomial, $`w = x(1-x)/(1-2x)`$, $`\alpha = \tfrac{1+x}{1-x}`$ and $`\beta = \tfrac{1+2x}{1-2x}`$.
   - Laplace's form of the addition theorem gives $`P_n(\alpha)P_n(\beta) = \tfrac1\pi\int_0^\pi P_n(\alpha\beta + \gamma\cos\varphi)\,d\varphi`$, with $`\gamma^2 = (\alpha^2-1)(\beta^2-1)`$.
   - Summing $`\sum_n w^nP_n(\xi) = (1 - 2w\xi + w^2)^{-1/2}`$ under the integral, for small $`x`$, and expanding binomially gives the closed form.
2. *Singularities.* Write $`t = x + 1/x`$, so $`q/x^2 = t^2 - 6t - 3`$. The argument $`z = 128x^4/q^2`$ lies in $`[1,\infty)`$, or $`q = 0`$, exactly when $`q = 8\sqrt2\mu x^2`$ with $`\mu \in [-1,1]`$. Then $`t = 3 \pm\sqrt{12 + 8\sqrt2\mu}`$ is real.
   - Either $`|x| = 1`$, or $`|x| = (|t| - \sqrt{t^2-4})/2 \ge x_0 = 1/d`$.
   - Equality holds only for $`\mu = 1`$ and $`x = x_0`$, where $`t_0 = 5 + 2\sqrt2`$.
   - Hence $`q \ne 0`$ on $`|x| \le x_0`$, and $`z \notin [1,\infty)`$ there except at $`z(x_0) = 1`$, a simple zero of $`1 - z`$. So $`A`$ is $`\Delta`$-analytic at $`x_0`$.
3. *Asymptotics.* By DLMF §15.4(ii) (see also 15.8.10), $`{}_2F_1(a,b;a+b;z) = -\tfrac{\Gamma(a+b)}{\Gamma(a)\Gamma(b)}\log(1-z) + O(1)`$, and $`\Gamma(\tfrac14)\Gamma(\tfrac34) = \pi\sqrt2`$. So $`A = -(\pi\sqrt2\,\sqrt{q(x_0)})^{-1}\log(1-x/x_0) + O(1)`$. Flajolet–Sedgewick Thms VI.2–VI.3 give $`c = 1/(\pi\sqrt2\sqrt{8\sqrt2}\,x_0) = d/(2^{9/4}\pi)`$.
4. *Matching Phuc.* $`d`$ is a root of $`d^2 - (5+2\sqrt2)d + 1`$, whose product with its conjugate is Kotesovec's quartic. So $`d^3 - 5d^2 + d = 2\sqrt2\,d^2`$ and $`\sqrt{d^3-5d^2+d}/(8\pi) = 2^{3/4}d/(8\pi) = d/(2^{9/4}\pi)`$. $`\blacksquare`$

**Checks** (`three_check.py`, `three_check_output.txt`): the closed form equals the defining series through $`x^{40}`$ exactly; the defining series matches the b-file; and $`c`$ agrees with the printed digits.

## 5. A187925

**Statement** (revision #50). A187925 is the coefficient of $`x^n`$ in $`\varphi(x)^n`$, where $`\varphi = 1+x+x^2+x^3+x^4`$. Kotesovec: $`a(n) \sim c\,d^n/\sqrt n`$, with $`27d^4-94d^3-15d^2-50d-125 = 0`$. Phuc: $`c = \sqrt{(3834d^3-2413d^2-3975d+66075)/(635800\pi)}`$.

**Theorem 5.** The conjecture is true.

*Proof.* Apply the saddle-point theorem for large powers (Flajolet–Sedgewick, Thm VIII.8, with $`A = 1`$, $`B = \varphi`$, $`\lambda = 1`$). Its hypotheses hold: $`\varphi`$ has nonnegative coefficients, $`\varphi(0) = 1`$, $`\varphi`$ is aperiodic, and $`x\varphi'/\varphi \to 4 > 1`$. The saddle point $`\zeta`$ is the unique positive root of $`\zeta\varphi'(\zeta) = \varphi(\zeta)`$, that is of $`3\zeta^4 + 2\zeta^3 + \zeta^2 - 1 = 0`$. The theorem gives

```math
a(n) = \frac{\varphi(\zeta)^n}{\zeta^{n+1}\sqrt{2\pi n\,\varphi''(\zeta)/\varphi(\zeta)}}\bigl(1 + O(1/n)\bigr).
```

So $`d = \varphi(\zeta)/\zeta`$ and $`\pi c^2 = \varphi(\zeta)/(2\zeta^2\varphi''(\zeta))`$. `three_check.py` verifies exactly, in the field $`\mathbb{Q}(\zeta)`$, that $`K(\varphi(\zeta)/\zeta) = 0`$ and that $`\pi c^2`$ equals Phuc's expression. Both identities hold at every conjugate, in particular at the positive root. $`\blacksquare`$

All 40 printed digits of $`c`$ match. $`a(2000)`$ divided by the asymptotic formula is $`0.999896`$.

## 6. A075514

**Statement** (revision #10). The entry defines $`a(n) = \sum_{k=0}^{n}\binom nk\binom{n+k}{k+1}^2\binom{n+k}{k}`$. Kotesovec: $`a(n) \sim c\,d^n/n^{3/2}`$, with $`4d^4-284d^3-112d^2-16d+1 = 0`$. Phuc: $`c = \sqrt{(1288d^3-90921d^2-64619d-10453)/(421572\pi^3)}`$.

**Theorem 6.** The conjecture is true.

*Proof.* Write $`t_k = \binom nk\binom{n+k}{k}^3 n^2/(k+1)^2`$.

1. The ratio $`t_{k+1}/t_k = (n-k)(n+k+1)^3/((k+1)^2(k+2)^2)`$ is strictly decreasing in $`k`$. So $`(t_k)`$ is log-concave, hence unimodal.
2. By Stirling's formula with Robbins' bounds, $`t_k = (2\pi n)^{-2}h(u)e^{ng(u)}e^{O(1/k+1/(n-k))}`$, where $`u = k/n`$ and
   ```math
   g(u) = -u\log u - (1-u)\log(1-u) + 3\bigl((1+u)\log(1+u) - u\log u\bigr), \qquad h(u) = \frac{(1+u)^{3/2}}{u^4(1-u)^{1/2}}.
   ```
3. $`g`$ is strictly concave on $`(0,1)`$, and $`g'(u) = \log\bigl((1-u)(1+u)^3/u^4\bigr)`$ vanishes only at $`\kappa`$, the root in $`(0,1)`$ of $`2\kappa^4+2\kappa^3-2\kappa-1 = 0`$ ($`\kappa = 0.9034\ldots`$). At this point $`e^{g(\kappa)} = (1+\kappa)^6/\kappa^4 = d`$.
4. The Laplace method gives $`a(n) = (2\pi)^{-3/2}h(\kappa)\gamma^{-1/2}d^nn^{-3/2}(1 + o(1))`$, where $`\gamma = -g''(\kappa) = \tfrac{1}{1-\kappa} - \tfrac{3}{1+\kappa} + \tfrac4\kappa`$.
   - Central range $`|k-\kappa n| \le n^{3/5}`$: a Gaussian sum.
   - Tails: bounded through unimodality by $`n+1`$ times the boundary term, which is exponentially smaller.

   Hence $`\pi^3c^2 = (1+\kappa)^3/(8\kappa^8(1-\kappa)\gamma)`$.
5. `three_check.py` verifies exactly, in $`\mathbb{Q}(\kappa)`$, that $`K((1+\kappa)^6/\kappa^4) = 0`$ and that this value of $`\pi^3c^2`$ equals Phuc's expression. $`\blacksquare`$

All 31 printed digits of $`c`$ match. $`a(1600)`$ divided by the asymptotic formula is $`0.99857`$, with the error decreasing like $`1/n`$.

---

## 7. Credit and prior work

- The asymptotic forms and decimal values of $`c`$ and $`d`$ are due to Vaclav Kotesovec (2013–2017, and 2024 for A122446). The closed-form conjectures are due to Le Duy Phuc (27–28 Nov 2026).
- The methods are classical:
  - A109143: cubic theta functions and the cubic inversion of the Borweins and Berndt–Bhargava–Garvan, the Hauptmodul of $`\Gamma_0(3)`$, and singularity analysis.
  - Section 2: the smooth implicit-function schema of Flajolet and Sedgewick.
  - Section 3: a fold-point version of the same analysis, with exact algebraic certificates.
  - Section 3.4: the Goulden–Jackson cluster method.
  - Sections 4–6: the Legendre addition theorem, the saddle-point method for large powers, and the Laplace method.
- Prior-work search, last run on 2 Dec 2026:
  - OEIS revision histories: none of the 25 entries has been edited after Phuc's conjecture or Kotesovec's approval of it, and none has a pending edit.
  - GitHub issues, pull requests and code search for each A-number: no proof found.
    - This includes the-omega-institute/trureturing, whose library covers Phuc's conjectures for A082489, A229049 and A023433 but none of these 25.
    - The only hits were two lefttosolve pull requests for A216359, which concern Peter Bala's binomial-sum conjecture in that entry, not Phuc's constant.
  - lefttosolve.com has no page for any of the other entries. A web search found nothing.

  We found no earlier proof of any of the 25 conjectures. For A122446, the value was already stated, without proof, by Kotesovec.

## 8. Not settled here

- Phuc's conjectures in A356481 (a hafnian constant) and A203639 were not attempted.
- His Nov 27–29 closed forms that are not labelled "Conjecture" were not examined. These involve Bessel, Lambert W and polylogarithm constants.
