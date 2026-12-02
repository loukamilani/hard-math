# Fourteen asymptotic-constant conjectures of Le Duy Phuc (OEIS, 27–28 Nov 2026)

Status: not peer reviewed, prepared with assistance from Claude (Anthropic). The proofs were written by one pass and refereed by a second pass. The second pass re-derived every exact identity with its own program, `nf_check.py`, and checked A109143 with its own program, `a109143_check.py`.

On 27–28 November 2026 Le Duy Phuc added closed-form conjectures for asymptotic constants to many OEIS entries. Vaclav Kotesovec had computed these constants numerically years earlier. Each conjecture was found numerically and is labelled "Conjecture" in the entry. This note proves fourteen of them:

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

Files in this folder:

- `README.md`: statements, proofs, checks and the prior-work search.
- `a109143_check.py` and `a109143_check_output.txt`: the A109143 check. It evaluates both closed forms to 120 digits and compares them with Kotesovec's printed digits. It confirms that the modular function $`t`$ takes the value $`-81`$ at $`\tau_0`$. It rebuilds the sequence as the exact cube root of the $`E_6`$ theta series and compares it with the OEIS b-files. Finally it compares the terms with the proved asymptotic formula. Run it as `python3 a109143_check.py b004007.txt b109143.txt`, where the two arguments are the OEIS b-files of A004007 and A109143.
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

## 3. Credit and prior work

- The asymptotic forms and decimal values of $`c`$ and $`d`$ are due to Vaclav Kotesovec (2013 and 2017). The closed-form conjectures are due to Le Duy Phuc (27–28 Nov 2026).
- The methods are classical. For A109143: cubic theta functions and the cubic inversion of the Borweins and Berndt–Bhargava–Garvan, the Hauptmodul of $`\Gamma_0(3)`$, and singularity analysis. For Section 2: the smooth implicit-function schema of Flajolet and Sedgewick.
- Prior-work search, last run on 2 Dec 2026:
  - OEIS revision histories: none of the fourteen entries had been edited after Phuc's conjecture or Kotesovec's subsequent edits, and none has a pending edit.
  - GitHub issues, pull requests and code search for each A-number: no proof found. This includes the-omega-institute/trureturing, whose library covers Phuc's conjectures for A082489, A229049 and A023433 but none of these fourteen.
  - lefttosolve.com and a web search: nothing.

  We found no earlier proof of any of the fourteen conjectures.

## 4. Not settled here

Phuc's conjectures for A216359, A216617, A216447, A200755, A200030, A200757, A122446 and A243412 have algebraic generating functions whose defining equation has negative coefficients or a $`1/A`$ term, so the Lemma does not apply directly. The same certificate method would check the constant, but proving that the dominant singularity is unique needs a separate argument, and we did not give one. A246455 (a Legendre-polynomial sum) was not attempted.
