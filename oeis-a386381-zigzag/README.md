# Four OEIS conjectures on A386381 and the Euler zigzag numbers: proofs

This note proves four divisibility statements that are recorded as conjectures in the On-Line Encyclopedia of Integer Sequences (OEIS), in the entries [A386381](https://oeis.org/A386381) and [A402435](https://oeis.org/A402435):

1. the formula for the 2-adic valuation of A386381 conjectured in A402435 (Peter Luschny, 2026);
2. "Conjecture 1" of A386381 (Mikhail Kurkov, 2025);
3. "Conjecture 2" of A386381, a statement about the Euler zigzag numbers A000111 (Mikhail Kurkov, 2025);
4. the conjecture that `2*A386381(n)` is divisible by `A060818(n)` (Peter Luschny, 2025).

All four statements are true. The proofs are elementary and complete in this file, apart from standard facts that are quoted (the von Staudt-Clausen theorem, the power series of the tangent, and the formulas of Legendre and Kummer for 2-adic valuations). A verification program (`verify.py`) recomputes the sequences from their OEIS definitions and checks every lemma and theorem numerically; its output is in `verify_results.txt`.

The note has not been peer reviewed; see [Status](#10-status).

Contents: [1. The statements](#1-the-statements) · [2. Notation and results](#2-notation-and-results) · [3. Lemma 0](#3-lemma-0-the-convolution-formula) · [4. Theorem 2 and Conjecture 1](#4-theorem-2-and-conjecture-1) · [5. Theorem 3 and Conjecture 2](#5-theorem-3-lemma-3-and-conjecture-2) · [6. Theorem A](#6-theorem-a-the-2-adic-valuation-of-a386381) · [7. Converses](#7-remarks-on-converses) · [8. Reproduce](#8-reproduce) · [9. Prior work](#9-prior-work) · [10. Status](#10-status) · [References](#references)

## 1. The statements

The OEIS texts below were read on 2 December 2026. All sequences have offset 0.

**The sequences.** A386363 (Mikhail Kurkov, Jul 19 2025) is the triangle $T(n,k)$, $0 \le k \le n$, defined by

```text
T(n, k) = T(n, k-1) + (n-2)*T(n-1, n-k) for 1 < k <= n, T(n, 1) = T(n-1, n-1) for n > 0, T(n, 0) = 0^n.
```

A386381 (Mikhail Kurkov, Jul 20 2025) is its main diagonal, $a(n) = T(n,n)$:

```text
1, 1, 1, 2, 8, 56, 640, 10960, 264640, 8581760, 360331520, 19031302400, ...
```

A000111 are the Euler zigzag (up/down) numbers $E(n)$, with exponential generating function $\sec x + \tan x$: 1, 1, 1, 2, 5, 16, 61, 272, 1385, ... A000010 is Euler's totient $\varphi$. A060818 is `2^(n - HammingWeight(n))`, the largest power of 2 dividing $n!$. A402435 (Peter Luschny, Nov 19 2026) is defined by a program; the Python version in the entry is

```python
def a(n: int) -> int:
    match n & 15:
        case _ if n & 1:     return 1 + n.bit_count()
        case 0 | 2 | 8 | 10: return 3 if n else 1
        case 4 | 12:         return 2
        case 6:              return 0
        case _:              return 1
```

**Statement (1).** A402435, comment by the author of the entry, Peter Luschny, Nov 19 2026:

```text
Conjecture: a(n) = n + 1 - valuation_2(A386381(n)) for n >= 1.
```

**Statements (2) and (3).** A386381, formula section, by the author of the entry, Mikhail Kurkov (entry of Jul 20 2025; the wording quoted here dates from Sep 2 2025, with small edits in Feb 2026):

```text
This sequence has surprising divisibility properties. Let E(n) = A000111(n) and phi(n) = A000010(n).
Conjecture 1: if d is a divisor of a(k), then d is also a divisor of a(m*d + k) where m is any natural number. In particular, a(k) is a divisor of a(m*a(k) + k) for any k >= 0 where m is any natural number.
Conjecture 2: if d > 2 is a divisor of E(k), then d is also a divisor of E(m*phi(d)+k) where m is any natural number. In particular, E(k) is a divisor of E(m*phi(E(k)) + k) for any k >= 0 (with single exception at k = 3) where m is any natural number.
```

**Statement (4).** A386381, formula section:

```text
From Peter Luschny, Jul 20 2025: (Start)
Conjecture: 2*a(n) is divisible by A060818(n). (End)
```

A402435 adds:

```text
If this conjecture is true then 2*A386381(n) is divisible by A060818(n), wich is a conjecture stated in A386381.
```

**History.** According to the edit history of A386381, both Kurkov conjectures were first stated (Jul 20 2025) as equivalences ("iff"). They were weakened to implications on Aug 31 2025 ("Minor edit to avoid some counterexamples") and reworded on Sep 2 2025. Section 7 says exactly when the converses hold.

## 2. Notation and results

Throughout, $a(n)$ is A386381, $T(n,k)$ is A386363 and $E(n)$ is A000111, so that

$$
y := \sec x + \tan x = \frac{1+\sin x}{\cos x} = \sum_ {n \ge 0} E(n) \frac{x^{n}}{n!} .
$$

For a nonzero rational number $r$, $v(r)$ is its 2-adic valuation. For an integer $n \ge 0$, $s(n)$ is the number of ones in the binary expansion of $n$. Two standard facts are used: Legendre's formula $v(n!) = n - s(n)$ and Kummer's formula $v\binom{n}{j} = s(j) + s(n-j) - s(n)$. The falling factorial is $(n)_ {j} = n(n-1)\cdots(n-j+1)$, so that $(n)_ {j} = j! \binom{n}{j}$. On formal power series, $D = d/dx$ and $\theta = xD$.

The numbering of the theorems follows the numbering of the statements: Theorem 2 treats statement (2), Theorem 3 treats statement (3), and Theorem A treats statements (1) and (4).

| Result | Content | Consequence |
|---|---|---|
| Lemma 0 | $a(n+2) = \sum_ {j} \binom{n}{j}^{2} j! E(j) a(n+1-j)$ | proves the formula stated in A386381 by Luschny (Nov 20 2026) |
| Theorem 2 | $a(k+md) \equiv a(d+1)^{m} a(k) \pmod{d}$ for $k \ge 1$ | Conjecture 1 is true |
| Theorem 3 | a Kummer congruence with Euler factor for $E(n)$ modulo odd prime powers | with Lemma 3', Conjecture 2 is true |
| Lemma 3' | $E(2j)$ is odd; $v(E(k)) = k - v(k+1)$ for odd $k$ | classical |
| Theorem A | $v(a(n))$ for every $n$ | statement (1) for all $n \ge 0$, and statement (4) |

## 3. Lemma 0: the convolution formula

**Lemma 0.** For every $n \ge 0$,

$$
a(n+2) = \sum_ {j=0}^{n} \binom{n}{j}^{2} j! E(j) a(n+1-j) .
$$

Equivalently, the power series $U(x) = \sum_ {n \ge 0} a(n+1) x^{n} / n!^{2}$ satisfies $D\theta U = yU$.

**Proof.** *Step 1: reduction to a Seidel-Entringer triangle.* For $m \ge 0$ and $0 \le j \le m$ put

$$
Q(m,j) = \frac{T(m+2,j+1)}{m!} .
$$

First, $Q(m,0) = T(m+2,1)/m! = T(m+1,m+1)/m! = a(m+1)/m!$. Next let $m \ge 1$ and $1 \le j \le m$. The defining recurrence with row $m+2$ and column $j+1$ (allowed, since $2 \le j+1 \le m+1$) reads $T(m+2,j+1) = T(m+2,j) + m T(m+1,m+1-j)$. Dividing by $m!$ and using $T(m+1,(m-j)+1)/(m-1)! = Q(m-1,m-j)$ gives

$$
Q(m,j) = Q(m,j-1) + Q(m-1,m-j) \qquad (1 \le j \le m) .
$$

Finally, the defining recurrence with row $m+2$ and column $m+2$ reads $T(m+2,m+2) = T(m+2,m+1) + m T(m+1,0)$, and $T(m+1,0) = 0$. Hence $T(m+2,m+2) = T(m+2,m+1)$ and $Q(m,m) = T(m+2,m+1)/m! = a(m+2)/m!$.

So $Q$ is a boustrophedon (Seidel-Entringer) triangle with left edge $\alpha(m) = a(m+1)/m!$ and right edge $\beta(m) = a(m+2)/m!$.

*Step 2: the boustrophedon theorem.* Let $\alpha(0), \alpha(1), \dots$ be rational numbers, let $Q(m,0) = \alpha(m)$ and $Q(m,j) = Q(m,j-1) + Q(m-1,m-j)$ for $1 \le j \le m$, and put $\beta(m) = Q(m,m)$. Then

$$
\sum_ {m \ge 0} \beta(m) \frac{x^{m}}{m!} = (\sec x + \tan x) \sum_ {m \ge 0} \alpha(m) \frac{x^{m}}{m!} .
$$

This is Theorem 1 of Millar, Sloane and Young [MSY]. (They state it for integer sequences and remark that the transformation makes sense over any ring; both sides are linear in $\alpha$.) For completeness, here is a short proof. Put $R(n,k) = Q(n+k,k)$ and

$$
G(x,z) = \sum_ {n,k \ge 0} R(n,k) \frac{x^{n} z^{k}}{n! k!} .
$$

The recurrence for $Q$ with $m = n+k+1$ and $j = k+1$ says $R(n,k+1) = R(n+1,k) + R(k,n)$ for all $n,k \ge 0$, because $Q(n+k,n) = R(k,n)$. In terms of $G$ this is

$$
(\partial_ {z} - \partial_ {x}) G(x,z) = G(z,x) .
$$

Write $G^{\sigma}(x,z) = G(z,x)$, so that the relation reads $(\partial_ {z} - \partial_ {x}) G = G^{\sigma}$. By the chain rule, $(\partial_ {z} - \partial_ {x}) G^{\sigma} = -\bigl( (\partial_ {z} - \partial_ {x}) G \bigr)^{\sigma} = -(G^{\sigma})^{\sigma} = -G$. Hence $(\partial_ {z} - \partial_ {x})^{2} G = -G$. In the variables $u = x+z$, $w = z-x$ we have $\partial_ {z} - \partial_ {x} = 2 \partial_ {w}$, so $4 \partial_ {w}^{2} G = -G$. A formal power series solution of this equation is determined by its terms of degree 0 and 1 in $w$, hence

$$
G = P(u) \cos(w/2) + S(u) \sin(w/2)
$$

for two power series $P, S$ in one variable. Exchanging $x$ and $z$ fixes $u$ and changes the sign of $w$, so the first-order relation becomes $-P \sin(w/2) + S \cos(w/2) = P \cos(w/2) - S \sin(w/2)$, that is, $S = P$. Setting $z = 0$ (so $u = x$, $w = -x$) and $x = 0$ (so $u = z$, $w = z$) gives

$$
\sum_ {n} \alpha(n) \frac{x^{n}}{n!} = G(x,0) = P(x) \bigl( \cos(x/2) - \sin(x/2) \bigr), \qquad \sum_ {k} \beta(k) \frac{x^{k}}{k!} = G(0,x) = P(x) \bigl( \cos(x/2) + \sin(x/2) \bigr) .
$$

The quotient of the two trigonometric factors is $(\cos(x/2) + \sin(x/2))^{2} / (\cos^{2}(x/2) - \sin^{2}(x/2)) = (1 + \sin x)/\cos x$. This proves the boustrophedon theorem.

*Step 3: conclusion.* By Steps 1 and 2,

$$
\sum_ {m \ge 0} a(m+2) \frac{x^{m}}{m!^{2}} = y \sum_ {m \ge 0} a(m+1) \frac{x^{m}}{m!^{2}} .
$$

Comparing the coefficients of $x^{n}$ gives $a(n+2)/n!^{2} = \sum_ {j} (E(j)/j!) \cdot a(n+1-j)/(n-j)!^{2}$, which is the convolution formula after multiplication by $n!^{2}$. Since $D\theta (x^{n}/n!^{2}) = x^{n-1}/(n-1)!^{2}$, the left-hand side is $D\theta U$. ∎

**Remarks.** Lemma 0 proves the two formulas contributed to A386381 by Peter Luschny on Nov 20 2026 (the convolution, and the description of $a(n+1)/n!^{2}$ as the coefficients of the power series $p$ with $(x p')' = (\sec x + \tan x) p$; one has to add the normalisation $p(0) = 1$). It also proves the row-sum formula of [A402436](https://oeis.org/A402436), which is the same convolution.

## 4. Theorem 2 and Conjecture 1

**Theorem 2.** Let $d \ge 1$. For all $q \ge 0$ and all $0 \le s \le d$,

$$
a(dq+1+s) \equiv a(d+1)^{q} a(1+s) \pmod{d} .
$$

Consequently $a(k+md) \equiv a(d+1)^{m} a(k) \pmod{d}$ for all $k \ge 1$ and $m \ge 0$.

**Corollary (Conjecture 1 of A386381).** If $d$ divides $a(k)$, then $d$ divides $a(k+md)$ for every $m \ge 0$. Here $k \ge 0$ is arbitrary.

**Proof of Theorem 2.** *Step 1.* If $n \ge 0$ and $r \ge 0$ are integers with $n \equiv r \pmod{d}$, then for every $j \ge 0$

$$
\binom{n}{j}^{2} j! \equiv \binom{r}{j}^{2} j! \pmod{d} .
$$

Indeed $\binom{n}{j}^{2} j! = \binom{n}{j} (n)_ {j}$, and there is the identity

$$
\binom{n}{j} (n)_ {j} - \binom{r}{j} (r)_ {j} = \Bigl[ \binom{n}{j} + \binom{r}{j} \Bigr] \cdot \Bigl[ (n)_ {j} - (r)_ {j} \Bigr] ,
$$

which holds because the two cross terms cancel: $\binom{r}{j} (n)_ {j} = j! \binom{r}{j} \binom{n}{j} = \binom{n}{j} (r)_ {j}$. The first bracket is an integer. The second bracket is divisible by $d$, because $(X)_ {j}$ is a polynomial in $X$ with integer coefficients. No division by $j!$ is involved, so it does not matter whether $d$ and $j!$ have common factors.

*Step 2.* Write $n = dq + r$ with $0 \le r \le d-1$. By Lemma 0 and Step 1, and since $\binom{r}{j} = 0$ for $j \gt r$,

$$
a(dq+r+2) \equiv \sum_ {j=0}^{r} \binom{r}{j}^{2} j! E(j) a(dq+1+(r-j)) \pmod{d} .
$$

The coefficients are the same as in Lemma 0 for $n = r$: $a(r+2) = \sum_ {j=0}^{r} \binom{r}{j}^{2} j! E(j) a(1+(r-j))$.

*Step 3.* Fix $q$. We show $a(dq+1+s) \equiv a(dq+1) a(1+s) \pmod{d}$ for $0 \le s \le d$ by induction on $s$. For $s = 0$ this holds because $a(1) = 1$. If it holds for all $s \le r$, where $0 \le r \le d-1$, then by Step 2

$$
a(dq+1+(r+1)) \equiv a(dq+1) \sum_ {j=0}^{r} \binom{r}{j}^{2} j! E(j) a(1+(r-j)) = a(dq+1) a(r+2) \pmod{d} .
$$

*Step 4.* The case $s = d$ of Step 3 is $a(d(q+1)+1) \equiv a(dq+1) a(d+1)$. By induction on $q$, $a(dq+1) \equiv a(d+1)^{q} \pmod{d}$, and Step 3 becomes the first assertion. For the second assertion write $k = dq+1+s$ with $0 \le s \le d-1$; then $a(k+md) \equiv a(d+1)^{q+m} a(1+s) \equiv a(d+1)^{m} a(k)$. ∎

**Proof of the Corollary.** For $k \ge 1$ this is immediate from Theorem 2. For $k = 0$ we have $a(0) = 1$, so $d = 1$ and there is nothing to prove. The "in particular" clause of Conjecture 1 is the case $d = a(k)$. ∎

## 5. Theorem 3, Lemma 3' and Conjecture 2

**Theorem 3 (Kummer congruence with Euler factor for the zigzag numbers).** Let $p$ be an odd prime, $e \ge 1$, and $\chi = (-1)^{(p-1)/2}$. Let $n \ge 0$, $m \ge 0$ and $n' = n + m \varphi(p^{e})$. Then

$$
\bigl( 1 - \chi^{n+1} p^{n'} \bigr) E(n') \equiv \chi^{m} \bigl( 1 - \chi^{n+1} p^{n} \bigr) E(n) \pmod{p^{e}} .
$$

So the Euler factor is $1 - p^{n}$ if $p \equiv 1 \pmod{4}$ or $n$ is odd, and $1 + p^{n}$ if $p \equiv 3 \pmod{4}$ and $n$ is even.

**Corollary 3.1.** Let $p$ be an odd prime, $e \ge 1$, $m \ge 0$.

- For every $n \ge 1$: $p^{e}$ divides $E(n)$ if and only if $p^{e}$ divides $E(n + m \varphi(p^{e}))$. (Both Euler factors are congruent to 1 modulo $p$.)
- If $p \equiv 1 \pmod{4}$ and $m \ge 1$, then $p^{e}$ divides $E(m \varphi(p^{e}))$. (Take $n = 0$: the right-hand side is 0, and the Euler factor on the left is congruent to 1 modulo $p$.)

Theorem 3 is classical in substance (see [Prior work](#9-prior-work)); the following proof is included to keep the note self-contained and because it treats even and odd indices together.

**Proof of Theorem 3.** We work in the ring $R = \mathbb{Z}[i, 1/2]$ of all numbers $(u + vi)/2^{k}$ with integers $u, v$ and $k \ge 0$.

*Step 1: auxiliary numbers.* For $c \in \lbrace i, -i \rbrace$ define $A_ {n}(c)$ by

$$
\frac{1}{1 - c e^{z}} = \sum_ {n \ge 0} A_ {n}(c) \frac{z^{n}}{n!} .
$$

(The constant term $1 - c$ of $1 - c e^{z}$ is not zero.) Multiplying by $1 - c e^{z}$ and comparing coefficients gives $(1-c) A_ {n}(c) = \delta_ {n,0} + c \sum_ {k \lt n} \binom{n}{k} A_ {k}(c)$, where $\delta_ {0,0} = 1$ and $\delta_ {n,0} = 0$ for $n \ge 1$. Since $1/(1-c) = (1+c)/2$ lies in $R$, induction on $n$ shows $A_ {n}(c) \in R$. In particular $A_ {0}(c) = (1+c)/2$.

*Step 2: relation with the zigzag numbers.* Put $t = e^{ix}$. From $\sin x = (t - 1/t)/(2i)$ and $\cos x = (t + 1/t)/2$,

$$
\sec x + \tan x = \frac{t^{2} + 2it - 1}{i (t^{2} + 1)} = \frac{(t+i)^{2}}{i (t+i)(t-i)} = \frac{t+i}{1+it} = -i + \frac{2i}{1 + i e^{ix}} .
$$

Since $1 + i e^{ix} = 1 - c e^{z}$ for $c = -i$ and $z = ix$, comparing coefficients of $x^{n}/n!$ gives

$$
E(n) = 2 i^{n+1} A_ {n}(-i) \qquad (n \ge 1) .
$$

The recurrence of Step 1 shows that $A_ {n}(i)$ is the complex conjugate of $A_ {n}(-i)$. Hence, for $n \ge 1$, $A_ {n}(i) = E(n) / (2 (-i)^{n+1}) = (-1)^{n+1} A_ {n}(-i)$.

*Step 3: removing the multiples of the prime.* Fix $c \in \lbrace i, -i \rbrace$ and put $M = p^{e}$. Note that $c^{L} \in \lbrace i, -i \rbrace$ for every odd $L$. Define

$$
A^{\ast}_ {n} = A_ {n}(c) - p^{n} A_ {n}(c^{p}) , \qquad \text{so that} \qquad \sum_ {n \ge 0} A^{\ast}_ {n} \frac{z^{n}}{n!} = \frac{1}{1 - c e^{z}} - \frac{1}{1 - c^{p} e^{pz}} .
$$

For odd $L$ and $w = c e^{z}$ the geometric sum $1 - w^{L} = (1 - w)(1 + w + \dots + w^{L-1})$ gives

$$
\frac{1}{1 - c e^{z}} = \frac{\sum_ {j=0}^{L-1} c^{j} e^{jz}}{1 - c^{L} e^{Lz}} .
$$

Use this with $L = M$, and use it again with $L = M/p$ after replacing $c$ by $c^{p}$ and $z$ by $pz$. The two denominators are both $1 - c^{M} e^{Mz}$, and the second numerator consists exactly of the terms of the first numerator with $p \mid j$. Therefore

$$
\sum_ {n \ge 0} A^{\ast}_ {n} \frac{z^{n}}{n!} = \Bigl( \sum_ {l \ge 0} S_ {l} \frac{z^{l}}{l!} \Bigr) \cdot \Bigl( \sum_ {k \ge 0} A_ {k}(c^{M}) M^{k} \frac{z^{k}}{k!} \Bigr), \qquad S_ {l} = \sum_ {0 \le j \lt M, \ p \nmid j} c^{j} j^{l} \in \mathbb{Z}[i] .
$$

The coefficient of $z^{n}/n!$ in a product of two exponential generating functions is a binomial convolution, so

$$
A^{\ast}_ {n} = \sum_ {k=0}^{n} \binom{n}{k} M^{k} A_ {k}(c^{M}) S_ {n-k} .
$$

Every factor lies in $R$, and no factorial appears in a denominator. Hence all terms with $k \ge 1$ lie in $M R = p^{e} R$, and for every $n \ge 0$

$$
A^{\ast}_ {n} \equiv A_ {0}(c^{M}) S_ {n} = \frac{1 + c^{M}}{2} \sum_ {0 \le j \lt M, \ p \nmid j} c^{j} j^{n} \pmod{p^{e} R} .
$$

*Step 4: Euler's theorem.* If $p \nmid j$ then $j^{n'} \equiv j^{n} \pmod{p^{e}}$. Hence $S_ {n'} \equiv S_ {n}$ modulo $p^{e} \mathbb{Z}[i]$ and, by Step 3, $A^{\ast}_ {n'} \equiv A^{\ast}_ {n} \pmod{p^{e} R}$.

*Step 5: the Euler factor.* Now take $c = -i$. Then $c^{p} = -i$ if $\chi = 1$ and $c^{p} = i$ if $\chi = -1$. We claim that for all $n \ge 0$

$$
2 i^{n+1} A^{\ast}_ {n} = \bigl( 1 - \chi^{n+1} p^{n} \bigr) E(n) .
$$

For $n \ge 1$, Step 2 gives $A_ {n}(c^{p}) = \chi^{n+1} A_ {n}(-i)$ in both cases, so $A^{\ast}_ {n} = (1 - \chi^{n+1} p^{n}) A_ {n}(-i)$, and the claim follows from $E(n) = 2 i^{n+1} A_ {n}(-i)$. For $n = 0$, $2i A^{\ast}_ {0} = i (c - c^{p}) = 1 - i c^{p} = 1 - \chi$, which is the claim because $E(0) = 1$.

*Step 6: conclusion.* Multiply the congruence of Step 4 by $2 i^{n'+1}$. Since $\varphi(p^{e}) = p^{e-1}(p-1)$ is even, $n'$ and $n$ have the same parity, so $\chi^{n'+1} = \chi^{n+1}$; and $i^{n'-n} = (i^{p-1})^{m p^{e-1}} = \chi^{m p^{e-1}} = \chi^{m}$. By Step 5,

$$
\bigl( 1 - \chi^{n+1} p^{n'} \bigr) E(n') \equiv \chi^{m} \bigl( 1 - \chi^{n+1} p^{n} \bigr) E(n) \pmod{p^{e} R} .
$$

Both sides are integers. Their difference $\Delta$ satisfies $\Delta / p^{e} \in R \cap \mathbb{Q} = \mathbb{Z}[1/2]$, and $p$ is odd, so $p^{e}$ divides $\Delta$ in $\mathbb{Z}$. ∎

**Remark (an explicit formula).** Steps 3 and 5 with $c = -i$ give, for all $n \ge 0$, the congruence $(1 - \chi^{n+1} p^{n}) E(n) \equiv i^{n+1} (1 + c^{M}) \sum_ {0 \le j \lt M, \ p \nmid j} (-i)^{j} j^{n}$ modulo $p^{e} \mathbb{Z}[i]$. The verification program checks Theorem 3 in this form as well.

**Lemma 3' (the prime 2).** $E(2j)$ is odd for every $j \ge 0$. For odd $k \ge 1$, $v(E(k)) = k - v(k+1)$.

**Proof.** Even indices: $\sec x = \sum_ {j} E(2j) x^{2j}/(2j)!$ and $\cos x \cdot \sec x = 1$ give $\sum_ {j=0}^{n} (-1)^{j} \binom{2n}{2j} E(2n-2j) = 0$ for $n \ge 1$. By induction, modulo 2, $E(2n) \equiv \sum_ {j=1}^{n} \binom{2n}{2j} = 2^{2n-1} - 1 \equiv 1$.

Odd indices: by the classical expansion $\tan x = \sum_ {j \ge 1} (-1)^{j-1} 2^{2j} (2^{2j} - 1) B_ {2j} x^{2j-1} / (2j)!$ with the Bernoulli numbers $B_ {2j}$ ([DLMF], 4.19.3),

$$
E(2j-1) = \frac{2^{2j} (2^{2j} - 1) \lvert B_ {2j} \rvert}{2j} .
$$

By the von Staudt-Clausen theorem ([IR], Chapter 15, Section 2), the denominator of $B_ {2j}$ is the product of the primes $q$ with $(q-1) \mid 2j$; it contains 2 exactly once, so $v(B_ {2j}) = -1$. Hence $v(E(2j-1)) = 2j - 1 - v(2j)$, which is the assertion for $k = 2j-1$. ∎

**Theorem (Conjecture 2 of A386381).** Let $d \gt 2$ and $k \ge 0$. If $d$ divides $E(k)$, then $d$ divides $E(k + m \varphi(d))$ for every $m \ge 0$.

**Proof.** Let $m \ge 1$ and $h = \varphi(d)$. Since $E(0), E(1), E(2), E(3) = 1, 1, 1, 2$ and $d \gt 2$ divides $E(k)$, we have $k \ge 4$. It suffices to show that every prime power $q^{f}$ dividing $d$ exactly (that is, $q^{f} \mid d$ and $q^{f+1} \nmid d$) divides $E(k + mh)$.

*Odd prime powers.* Let $q$ be odd. Since $\varphi$ is multiplicative, $h = \varphi(q^{f}) \varphi(d/q^{f})$ is a multiple of $\varphi(q^{f})$. As $k \ge 1$ and $q^{f}$ divides $E(k)$, Corollary 3.1 shows that $q^{f}$ divides $E(k + mh)$.

*The prime 2.* Let $2^{f}$ divide $d$ exactly, with $f \ge 1$. Now $E(k)$ is even, so $k$ is odd by Lemma 3', and $f \le v(E(k)) = k - v(k+1) \le k - 1$. Since $d \gt 2$, $h$ is even; moreover $h \ge \varphi(2^{f}) = 2^{f-1}$. So $k' = k + mh$ is odd, and $t := k' - f \ge 1 + 2^{f-1} \ge f + 1$. Therefore $k' + 1 = t + f + 1 \le 2t \le 2^{t}$, which forces $v(k'+1) \le t$, and Lemma 3' gives $v(E(k')) = k' - v(k'+1) \ge k' - t = f$. ∎

The "in particular" clause of Conjecture 2 follows by taking $d = E(k)$, which is larger than 2 for $k \ge 4$; for $k \le 2$ it is trivial because $E(k) = 1$. The exception $k = 3$ is real: $E(3) = 2$, $\varphi(2) = 1$, and $E(4) = 5$ is odd.

## 6. Theorem A: the 2-adic valuation of A386381

**Theorem A.**

- For every $N \ge 0$: $v(a(2N+1)) = v((2N)!) = 2N - s(N)$.
- For every $N \ge 1$: $v(a(2N)) = 2N - 2 + \rho(N)$, where $\rho(N)$ depends only on $N$ modulo 8:

| $N \bmod 8$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| $\rho(N)$ | 0 | 0 | 1 | 3 | 0 | 0 | 1 | 2 |

**Corollary A1 (statement (1), the conjecture of A402435).** For every $n \ge 0$, the value of the A402435 program at $n$ equals $n + 1 - v(a(n))$.

**Proof.** For $n = 0$ both sides are 1. For odd $n = 2N+1$: $n + 1 - v(a(n)) = 2 + s(N) = 1 + s(n)$, which is the value of the program. For even $n = 2N \ge 2$: $n + 1 - v(a(n)) = 3 - \rho(N)$, and $n \bmod 16 = 2 (N \bmod 8)$. By the table this is 3 for $n \bmod 16 \in \lbrace 0, 2, 8, 10 \rbrace$, 2 for $n \bmod 16 \in \lbrace 4, 12 \rbrace$, 0 for $n \bmod 16 = 6$ and 1 for $n \bmod 16 = 14$, as in the program. ∎

**Corollary A2 (statement (4)).** For every $n \ge 0$, $2a(n)$ is divisible by $2^{n - s(n)}$, which is A060818 at $n$. Equality $v(2a(n)) = n - s(n)$ holds exactly for $n = 2$ and for $n = 2^{k}$ with $k \ge 3$.

**Proof.** For $n = 0$ the divisor is 1. For odd $n = 2N+1$: $v(2a(n)) = 2N + 1 - s(N) = n - s(n) + 1$, because $s(n) = s(N) + 1$. For even $n = 2N \ge 2$: $v(2a(n)) = n - 1 + \rho(N) \ge n - 1 \ge n - s(n)$, with equality if and only if $\rho(N) = 0$ and $s(N) = 1$, that is, $N = 1$ or $N = 2^{t}$ with $t \ge 2$. ∎

The proof of Theorem A has three steps.

### Step 1. A recurrence that involves only tangent numbers

**Proposition (S).** For every $n \ge 0$,

$$
a(n+3) = (n^{2} + 2n + 2) a(n+1) + \sum_ {k \ \mathrm{odd}, \ 1 \le k \le n} \binom{n}{k}^{2} k! E(k) \Bigl[ (2n - 2k + 3) a(n-k+2) - (n-k)^{2} a(n-k) \Bigr] .
$$

**Proof.** Recall $U = \sum_ {n} a(n+1) x^{n}/n!^{2}$ and $D\theta U = yU$ (Lemma 0). We need three facts about $y = \sec x + \tan x$:

$$
y' = \frac{1 + y^{2}}{2}, \qquad y'' = y y', \qquad \tan x = \frac{y^{2} - 1}{2y} .
$$

(Indeed $y' = y \sec x$ and $1 + y^{2} = 2y \sec x$; the third identity holds because $1/y = \sec x - \tan x$.) Since $D\theta = D + xD^{2}$, there is the Leibniz rule

$$
D\theta (fG) = f \cdot D\theta G + 2 f' \cdot \theta G + (D\theta f) \cdot G .
$$

Using these facts and $D\theta U = yU$ we compute three expressions in terms of $U$ and $\theta U$:

$$
(D\theta)^{2} U = D\theta (yU) = y^{2} U + 2 y' \theta U + (y' + x y'') U = (1 + y^{2}) \theta U + \tfrac{1}{2} (3y^{2} + 1 + xy + xy^{3}) U ,
$$

$$
\tan x \cdot \bigl[ (2\theta + 3) D\theta U - xU \bigr] = \frac{y^{2} - 1}{2y} \bigl[ 2y \theta U + (x y^{2} + 3y) U \bigr] = (y^{2} - 1) \theta U + \tfrac{1}{2} (y^{2} - 1)(xy + 3) U ,
$$

$$
x \cdot D\theta U + 2 (\theta + 1) U = 2 \theta U + (xy + 2) U .
$$

The second and third expressions add up to the first one: the coefficients of $\theta U$ are $(y^{2} - 1) + 2 = 1 + y^{2}$, and the coefficients of $U$ are $\tfrac{1}{2}(xy^{3} + 3y^{2} - xy - 3) + xy + 2 = \tfrac{1}{2}(xy^{3} + 3y^{2} + xy + 1)$. Hence

$$
(D\theta)^{2} U = x \cdot D\theta U + 2 (\theta + 1) U + \tan x \cdot \bigl[ (2\theta + 3) D\theta U - xU \bigr] .
$$

The secant has been eliminated. Now extract coefficients. For $F = \sum_ {n} f_ {n} x^{n}/n!^{2}$ write $c_ {n}(F) = f_ {n}$. Then

$$
c_ {n}(D\theta F) = f_ {n+1}, \quad c_ {n}(\theta F) = n f_ {n}, \quad c_ {n}(xF) = n^{2} f_ {n-1}, \quad c_ {n}(FG) = \sum_ {k=0}^{n} \binom{n}{k}^{2} c_ {k}(F) c_ {n-k}(G) ,
$$

and $c_ {k}(\tan x) = k! E(k)$ for odd $k$, $c_ {k}(\tan x) = 0$ for even $k$. With $c_ {n}(U) = a(n+1)$ we get $c_ {n}((D\theta)^{2} U) = a(n+3)$, $c_ {n}(x \cdot D\theta U + 2(\theta+1)U) = (n^{2} + 2n + 2) a(n+1)$, and $c_ {l}((2\theta+3) D\theta U - xU) = (2l+3) a(l+2) - l^{2} a(l)$. This gives (S). ∎

**Collected form.** For every $n \ge 0$,

$$
a(n+3) = \sum_ {i=0}^{\lfloor n/2 \rfloor} \Omega(n,i) a(n+1-2i) ,
$$

where $\Omega(n,0) = 2(n+1)(n^{2}+1)$ and, for $i \ge 1$ and $\nu = n - 2i$,

$$
\Omega(n,i) = \binom{n}{2i}^{2} (2i)! \Bigl[ \nu^{2} (2\nu + 1) \frac{E(2i+1)}{2i+1} - 2i E(2i-1) \Bigr] .
$$

**Proof.** In (S), the coefficient of $a(n+1-2i)$ comes from the first term (for $i = 0$), from the term $k = 2i+1$ of the first part of the bracket, and from the term $k = 2i-1$ of the second part (for $i \ge 1$). For $i = 0$ this gives $n^{2} + 2n + 2 + n^{2}(2n+1) = 2(n+1)(n^{2}+1)$. For $i \ge 1$ it gives

$$
\Omega(n,i) = \binom{n}{2i+1}^{2} (2i+1)! E(2i+1) (2\nu + 1) - \binom{n}{2i-1}^{2} (2i-1)! E(2i-1) (\nu + 1)^{2} ,
$$

which is an integer, and the stated formula follows from $\binom{n}{2i+1} = \binom{n}{2i} \nu / (2i+1)$ and $\binom{n}{2i-1} (\nu + 1) = 2i \binom{n}{2i}$. Terms with $2i \gt n$ vanish (for $2i = n+1$ because of the factor $(n-k)^{2}$ with $k = n$), so $a(0)$ does not occur. ∎

### Step 2. Even indices

For $N \ge 1$ put $B(N) = a(2N)/4^{N-1}$. The collected form with $n = 2N-1$, divided by $4^{N}$, reads

$$
B(N+1) = \sum_ {i=0}^{N-1} \omega_ {i}(N) B(N-i), \qquad \omega_ {i}(N) = \frac{\Omega(2N-1,i)}{4^{i+1}} .
$$

Here $\omega_ {i}(N) = 0$ for $i \ge N$, because then $\binom{2N-1}{2i} = 0$.

**(a) The first four coefficients.** With $E(1), E(3), E(5), E(7) = 1, 2, 16, 272$:

$$
\omega_ {0}(N) = 2N (2N^{2} - 2N + 1), \qquad \omega_ {1}(N) = \frac{(2N-1)^{2} (N-1)^{2} (N-2) (4N^{2} - 9N + 6)}{3} ,
$$

$$
\omega_ {2}(N) = \frac{3}{5} \binom{2N-1}{4}^{2} \bigl( 2\nu^{2} (2\nu + 1) - 5 \bigr) \ \text{ with } \nu = 2N-5, \qquad \omega_ {3}(N) = \frac{45}{7} \binom{2N-1}{6}^{2} \bigl( 17 \nu^{2} (2\nu + 1) - 42 \bigr) \ \text{ with } \nu = 2N-7 .
$$

(For $\omega_ {1}$ use $\binom{2N-1}{2} = (2N-1)(N-1)$ and, with $\nu = 2N-3$, $\nu^{2}(2\nu+1) - 3 = 4(N-2)(4N^{2} - 9N + 6)$.) All four have odd denominators, so their 2-adic valuations are at least 0.

**(b) A bound for the other coefficients.** Let $i \ge 2$. By Lemma 3', $v(E(2i+1)) = 2i - v(i+1)$ and $v(2i E(2i-1)) = 2i - 1$. By Legendre's formula, $v((2i)!) = 2i - s(i)$. The factors $\nu^{2}(2\nu+1)/(2i+1)$ and $\binom{2N-1}{2i}^{2}$ have valuation at least 0. Hence, whenever $\omega_ {i}(N) \ne 0$,

$$
v(\omega_ {i}(N)) \ge (2i - s(i)) + \bigl( 2i - \max(1, v(i+1)) \bigr) - 2(i+1) = 2i - 2 - s(i) - \max(1, v(i+1)) =: b(i) .
$$

One finds $b(2) = b(3) = 0$ and $b(4), b(5), b(6), b(7) = 4, 5, 7, 6$. If $2^{t} \le i \lt 2^{t+1}$ with $t \ge 3$, then $s(i) \le t+1$ and $v(i+1) \le t+1$, so $b(i) \ge 2^{t+1} - 2t - 4 \ge 6$. Consequently:

- every $\omega_ {i}(N)$ has valuation at least 0; being an integer divided by a power of 4, it is an integer;
- $\omega_ {i}(N) \equiv 0 \pmod{16}$ for all $i \ge 4$.

By induction from $B(1) = a(2) = 1$, every $B(N)$ is an integer, that is, $4^{N-1}$ divides $a(2N)$. Moreover, for all $N \ge 1$,

$$
B(N+1) \equiv \omega_ {0}(N) B(N) + \omega_ {1}(N) B(N-1) + \omega_ {2}(N) B(N-2) + \omega_ {3}(N) B(N-3) \pmod{16} ,
$$

where terms with $N - i \le 0$ are absent.

**(c) Periodicity.** For $i \le 3$, the residue of $\omega_ {i}(N)$ modulo 16 depends only on $N$ modulo 16. For $\omega_ {0}$ and $3\omega_ {1}$ this is clear, because they are polynomials in $N$ with integer coefficients, and 3 is invertible modulo 16. For $\omega_ {2}$ and $\omega_ {3}$, note first that for $0 \le r \le 7$ and all $n \ge 0$

$$
\binom{n+32}{r} = \sum_ {l=0}^{r} \binom{32}{l} \binom{n}{r-l} \equiv \binom{n}{r} \pmod{8} ,
$$

because $\binom{32}{l} = (32/l) \binom{31}{l-1}$ is divisible by 8 for $1 \le l \le 7$. Secondly, if $u \equiv u' \pmod{8}$ then $u^{2} \equiv u'^{2} \pmod{16}$, since $u^{2} - u'^{2} = (u - u')(u + u')$ and $u + u'$ is even. So $\binom{2N-1}{4}^{2}$ and $\binom{2N-1}{6}^{2}$ modulo 16 depend only on $N$ modulo 16. The remaining factors of $5 \omega_ {2}$ and $7 \omega_ {3}$ are polynomials in $N$ with integer coefficients, and 5 and 7 are invertible modulo 16.

**(d) The table.** Define $\beta(r)$ for $r$ modulo 16 by

| $r$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\beta(r)$ | 1 | 2 | 8 | 7 | 9 | 10 | 12 | 7 | 9 | 2 | 8 | 7 | 9 | 10 | 12 | 15 |

**Claim.** $B(N) \equiv \beta(N \bmod 16) \pmod{16}$ for all $N \ge 1$.

The base cases are $B(1), B(2), B(3), B(4) = 1, 2, 40, 4135 \equiv 1, 2, 8, 7$ (from $a(2), a(4), a(6), a(8) = 1, 8, 640, 264640$). For the induction step let $N \ge 4$ and assume the claim for $N, N-1, N-2, N-3$. By (b) and (c), $B(N+1) \equiv \sum_ {i=0}^{3} \omega_ {i}(N) \beta(N-i)$, and the right-hand side depends only on $r = N \bmod 16$. The following table lists, for each $r$, the residues of $\omega_ {0}, \dots, \omega_ {3}$ modulo 16, the four values of $\beta$, and the resulting sum modulo 16, which in every row equals $\beta(r+1)$.

| $r = N \bmod 16$ | $\omega_ {0}$ | $\omega_ {1}$ | $\omega_ {2}$ | $\omega_ {3}$ | $\beta(r)$ | $\beta(r-1)$ | $\beta(r-2)$ | $\beta(r-3)$ | sum mod 16 | $\beta(r+1)$ |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 12 | 15 | 3 | 15 | 12 | 10 | 9 | 1 | 1 |
| 1 | 2 | 0 | 0 | 0 | 1 | 15 | 12 | 10 | 2 | 2 |
| 2 | 4 | 0 | 0 | 0 | 2 | 1 | 15 | 12 | 8 | 8 |
| 3 | 14 | 4 | 15 | 0 | 8 | 2 | 1 | 15 | 7 | 7 |
| 4 | 8 | 12 | 7 | 3 | 7 | 8 | 2 | 1 | 9 | 9 |
| 5 | 10 | 0 | 12 | 0 | 9 | 7 | 8 | 2 | 10 | 10 |
| 6 | 12 | 0 | 12 | 12 | 10 | 9 | 7 | 8 | 12 | 12 |
| 7 | 6 | 4 | 15 | 0 | 12 | 10 | 9 | 7 | 7 | 7 |
| 8 | 0 | 12 | 7 | 11 | 7 | 12 | 10 | 9 | 9 | 9 |
| 9 | 2 | 0 | 0 | 0 | 9 | 7 | 12 | 10 | 2 | 2 |
| 10 | 4 | 0 | 0 | 0 | 2 | 9 | 7 | 12 | 8 | 8 |
| 11 | 14 | 4 | 7 | 0 | 8 | 2 | 9 | 7 | 7 | 7 |
| 12 | 8 | 12 | 15 | 11 | 7 | 8 | 2 | 9 | 9 | 9 |
| 13 | 10 | 0 | 12 | 0 | 9 | 7 | 8 | 2 | 10 | 10 |
| 14 | 12 | 0 | 12 | 12 | 10 | 9 | 7 | 8 | 12 | 12 |
| 15 | 6 | 4 | 7 | 0 | 12 | 10 | 9 | 7 | 15 | 15 |

(Example, row 4: $8 \cdot 7 + 12 \cdot 8 + 7 \cdot 2 + 3 \cdot 1 = 169 \equiv 9$.) This proves the claim.

Since $\beta(r)$ is never 0 modulo 16, $v(B(N)) = v(\beta(N \bmod 16))$, and by inspection of the values of $\beta$ this is $\rho(N)$. Therefore $v(a(2N)) = 2N - 2 + \rho(N)$, which is the second part of Theorem A.

### Step 3. Odd indices

**Identity (O).** For every $N \ge 0$,

$$
a(2N+1) = \sum_ {j=0}^{N} (-1)^{j} a(2N+2-2j) \Bigl[ \binom{2N}{2j}^{2} (2j)! + \binom{2N}{2j-1}^{2} (2j-1)! \Bigr] ,
$$

where the second term in the bracket is absent for $j = 0$.

**Proof.** Write Lemma 0 as $\cos x \cdot D\theta U = (1 + \sin x) U$, and split $U = U_ {0} + U_ {1}$ into its even and odd parts. The operator $D\theta$ maps odd series to even series and conversely, so the even part of the equation is $\cos x \cdot D\theta U_ {1} = U_ {0} + \sin x \cdot U_ {1}$. Apply $c_ {2N}$ (notation of Step 1), using $c_ {2j}(\cos x) = (-1)^{j} (2j)!$, $c_ {2j-1}(\sin x) = (-1)^{j-1} (2j-1)!$, $c_ {2N}(U_ {0}) = a(2N+1)$, $c_ {2N-2j}(D\theta U_ {1}) = a(2N+2-2j)$ and $c_ {2N-2j+1}(U_ {1}) = a(2N+2-2j)$. ∎

**Valuations.** Put $V = 2N - s(N) = v((2N)!)$. From Step 2 we use only $v(a(2m)) \ge 2m - 2$ for $m \ge 1$, and $a(2) = 1$.

- The first term for $j = N$ is $a(2) \binom{2N}{2N}^{2} (2N)! = (2N)!$, of valuation exactly $V$.
- First terms with $0 \le j \le N-1$. By Kummer's formula $v\binom{2N}{2j} = s(j) + s(N-j) - s(N) = v\binom{N}{j}$. The valuation of the term is at least $(2N - 2j) + 2 v\binom{N}{j} + (2j - s(j)) = V + v\binom{N}{j} + s(N-j) \ge V + 1$, since $N - j \ge 1$.
- Second terms, $1 \le j \le N$. Here $v\binom{2N}{2j-1} = s(2j-1) + s(2N-2j+1) - s(2N) = s(j-1) + s(N-j) + 2 - s(N)$ and $v((2j-1)!) = 2j - 2 - s(j-1)$. The valuation of the term is at least

$$
(2N - 2j) + 2 \bigl( s(j-1) + s(N-j) + 2 - s(N) \bigr) + \bigl( 2j - 2 - s(j-1) \bigr) = V + \bigl[ 2 + s(j-1) + 2 s(N-j) - s(N) \bigr] .
$$

The bracket is at least $1 + s(N-j) \ge 1$, because $s(j-1) + s(N-j) \ge s(N-1) \ge s(N) - 1$.
Here we used that binary digit sums are subadditive, and that $s(N) = s(N-1) + 1 - v(N)$.

So exactly one term of (O) has valuation $V$ and all others have larger valuation. Hence $v(a(2N+1)) = V$, which is the first part of Theorem A. ∎

## 7. Remarks on converses

**Conjecture 1.** By Theorem 2, $a(k+md) \equiv g^{m} a(k) \pmod{d}$ for $k \ge 1$, where $g = a(d+1)$. If $\gcd(g, d) = 1$, then for $k \ge 1$ the converse holds: $d$ divides $a(k+md)$ if and only if $d$ divides $a(k)$. Without this hypothesis the converse can fail. Examples: $d = 2$, $k = 1$ (here $a(1) = 1$ and $a(3) = 2$), and $d = 5$, $k = 1$ (here $a(1) = 1$ and $a(6) = 640$). In fact Theorem 2 with $d = 5$ and $a(6) \equiv 0$ shows that 5 divides $a(n)$ for all $n \ge 6$. The only primes $q \lt 1500$ dividing $a(q+1)$ are 2 and 5 (computed). The multiplicative congruence of Theorem 2 does not extend to $k = 0$: for $d = 2$, $a(2) = 1$ but $a(3) a(0) = 2$.

**Conjecture 2.** For odd $d$ and $k \ge 1$ the converse holds, by Corollary 3.1 applied to each prime power dividing $d$ exactly: $d$ divides $E(k)$ if and only if $d$ divides $E(k + m\varphi(d))$. It fails at $k = 0$: by Corollary 3.1, every prime power $p^{e}$ with $p \equiv 1 \pmod{4}$ divides $E(m \varphi(p^{e}))$ for $m \ge 1$, while $E(0) = 1$; for example 5 divides $E(4) = 5$ and 25 divides $E(20)$. For even $d$ it fails because of the prime 2: 4 divides $E(5) = 16$ but not $E(3) = 2$, and $\varphi(4) = 2$.

This explains why the original "iff" formulations had to be weakened.

## 8. Reproduce

Requirements: Python 3.8 or newer; only the standard library is used. If `sympy` is installed, one extra symbolic check is run.

```sh
python3 verify.py > verify_results.txt     # full ranges; a few minutes on one core
python3 verify.py --quick                  # reduced ranges; about 15 seconds
```

Optionally the program also compares its sequences with OEIS b-files:

```sh
mkdir bfiles
for A in 386381 000111 386363 060818; do curl -s -o bfiles/b$A.txt https://oeis.org/A$A/b$A.txt; done
python3 verify.py --bfiles bfiles > verify_results.txt
```

The file `verify_results.txt` in this folder was produced in this way (b-files downloaded on 2 December 2026, Python 3.13, sympy 1.14). The program exits with status 0 and prints `RESULT: all checks passed` if no check fails.

What is checked (exact integer or rational arithmetic throughout):

| Item | Range |
|---|---|
| A386363, A386381, A000111, A060818, A402435, A402436 recomputed from their definitions and compared with the OEIS data (and b-files) | all available terms |
| $E(n)$ against the generating function: $\cos x \cdot y = 1 + \sin x$ | $n \le 1200$ |
| Lemma 0: reduction to the triangle $Q$; boustrophedon theorem for random rational left edges; convolution formula | rows up to 148; 25 trials; $n \lt 300$ |
| Theorem 2: identity and congruence of Step 1; $a(dq+1+s) \equiv a(d+1)^{q} a(1+s)$ | $d \le 749$, indices up to 1500 |
| Conjecture 1 directly, including $k = 0$ | $d \le 300$, indices up to 1500 |
| Theorem 3: Steps 1 and 2; the exact identity of Step 3; the explicit formula (all in exact Gaussian arithmetic) | $n \le 40$; $M \le 27$, $n \le 16$; prime powers up to 300, $n \le 60$ |
| Theorem 3 and Corollary 3.1 | all 455 odd prime powers up to 3000, all $n \ge 0$ with $n' \le 6100$ |
| Lemma 3' | indices up to 6100 |
| Conjecture 2 directly | $3 \le d \le 500$, indices up to 2400; all prime powers up to 3000, indices up to 6100 |
| Recurrence (S) and collected form; integrality and valuation bounds of $\omega_ {i}$ | $n \lt 250$ |
| The 16-row table, periodicity of $\omega_ {i}$ modulo 16, $B(N) \equiv \beta(N \bmod 16)$ | recomputed; $N \le 750$ |
| Identity (O) and the valuation of each of its terms | $N \le 200$ |
| Theorem A, statement (1), statement (4) | $0 \le n \le 1500$ |
| Operator identity of Step 1 (symbolic, needs sympy) | exact |

## 9. Prior work

**OEIS.** As of 2 December 2026 the entries A386381 and A402435 list all four statements as conjectures. We found no proof or reference to a proof in the entries A386381, A386363, A402435, A402436, A000111, in their link sections, or in the edit histories of A386381 and A402435, and none in a web and arXiv search.

**Lemma 0.** The boustrophedon theorem is Theorem 1 of [MSY]. The convolution formula was stated in A386381 by Peter Luschny (Nov 20 2026) without proof. We found no source for the reduction of Kurkov's triangle A386363 to a boustrophedon triangle.

**Theorem 2, Proposition (S), Theorem A.** We found no source for these.

**Theorem 3.** This is a classical kind of statement, and we do not claim it as new.

- For even $n$ it is Kummer's congruence for the Euler (secant) numbers. In the present form, with the factors $1 \mp p^{n}$ and written for the signed Euler numbers $(-1)^{n/2} E(n)$, it is Theorem 3.1 of Chen [Ch] (whose Remark 3.7 contains the case $n = 0$). Metsänkylä [Me] points out that it is a special case of Kummer's congruences for generalized Bernoulli numbers, first proved by Carlitz [Ca].
- For odd $n$ the numbers $E(n)$ are the tangent numbers, $E(n) = \pm 2^{n} G_ {n+1}/(n+1)$ with the Genocchi numbers $G_ {m}$, and the statement is equivalent to a Kummer congruence for $(1 - p^{m-1}) G_ {m}/m$ that holds for all $m \ge 1$. Congruences of this type are in Cenkci [Ce] (Theorem 3.4 with $x = 0$) and Young [Yo]; we did not check these two papers line by line. "Kummer's congruence for the tangent numbers" is already used by Knuth and Buckholtz [KB], who cite Nielsen's 1923 treatise.
- Knuth and Buckholtz [KB] (Theorems 1 to 3) proved that $E(n)$ modulo $p^{e}$ is periodic for $n \ge e$ with period $p^{e-1}(p-1)$ if $p \equiv 1 \pmod{4}$ and $2p^{e-1}(p-1)$ if $p \equiv 3 \pmod{4}$; Theorem 3 gives this, because the Euler factors are congruent to 1 modulo $p^{e}$ for $n \ge e$. Güleç [Gu] determines the exact period and studies the preperiod, using the same splitting into terms with $p \nmid j$ and $p \mid j$ as in Step 3 above.

We found no source that states Conjecture 2 (propagation of divisors with step $\varphi(d)$, for all indices including the preperiod and for the prime 2). Given Theorem 3 and Lemma 3' its proof is short.

**Lemma 3'.** Classical: the formula for the tangent numbers and the von Staudt-Clausen theorem.

## 10. Status

- Not peer reviewed. No mathematician has refereed this note yet. Corrections are welcome.
- The proofs were prepared with assistance from Claude (an AI system made by Anthropic). They were then checked in a separate pass, also carried out with Claude, in which every step was re-derived and all numerical checks were redone with independently written code (`verify.py`). No error was found in that pass; the statement on prior work for Theorem 3 was corrected, and some details were made explicit.
- Computer checks cover finite ranges only (Section 8) and are not part of the proofs, with one exception: the 16-row table in Section 6 is a finite computation on which the proof of Theorem A depends. It can be checked by hand from the formulas for $\omega_ {0}, \dots, \omega_ {3}$, and `verify.py` recomputes it.
- Results quoted without proof: the von Staudt-Clausen theorem and the power series of $\tan x$ (both in Lemma 3'), Legendre's and Kummer's formulas for the 2-adic valuation of factorials and binomial coefficients, and Euler's theorem.
- Open observation, not proved here: $B(N + 2^{k}) \equiv B(N) \pmod{2^{k}}$ for $2 \le k \le 9$ and all $N \ge 1$ with $N + 2^{k} \le 750$, where $B(N) = a(2N)/4^{N-1}$. (`verify.py` prints this as an observation.)

## References

- [Ca] L. Carlitz, Arithmetic properties of generalized Bernoulli numbers, J. Reine Angew. Math. 202 (1959), 174-182.
- [Ce] M. Cenkci, Strong versions of Kummer-type congruences for Genocchi numbers and polynomials and tangent coefficients, Acta Math. Univ. Ostrav. 13 (2005), 3-11. <https://dml.cz/dmlcz/137464>
- [Ch] K.-W. Chen, Congruences for Euler numbers, Fibonacci Quart. 42 (2004), 128-140. <https://www.mathstat.dal.ca/FQ/Papers1/42-2/quartchenkwang02_2004.pdf>
- [DLMF] NIST Digital Library of Mathematical Functions, formula 4.19.3. <https://dlmf.nist.gov/4.19>
- [Gu] B. Güleç, Modular periodicity of the Euler up/down numbers at odd prime powers, arXiv:2608.27058 (2026). <https://arxiv.org/abs/2608.27058>
- [IR] K. Ireland and M. Rosen, A Classical Introduction to Modern Number Theory, 2nd ed., Springer, 1990, Chapter 15.
- [KB] D. E. Knuth and T. J. Buckholtz, Computation of tangent, Euler, and Bernoulli numbers, Math. Comp. 21 (1967), 663-688. <https://doi.org/10.1090/S0025-5718-1967-0221735-9>
- [Me] T. Metsänkylä, Note on Kummer's congruences for Euler numbers, Fibonacci Quart. 52 (2014), 160-162. <https://www.mathstat.dal.ca/FQ/Papers1/52-2/Metsankyla.pdf>
- [MSY] J. Millar, N. J. A. Sloane and N. E. Young, A new operation on sequences: the boustrophedon transform, J. Combin. Theory Ser. A 76 (1996), 44-54. <https://arxiv.org/abs/math/0205218>
- [Yo] P. T. Young, Kummer congruences for values of Bernoulli and Euler polynomials, Acta Arith. 99 (2001), 277-288.
- OEIS Foundation Inc., The On-Line Encyclopedia of Integer Sequences, entries [A386381](https://oeis.org/A386381), [A386363](https://oeis.org/A386363), [A402435](https://oeis.org/A402435), [A402436](https://oeis.org/A402436), [A000111](https://oeis.org/A000111), [A060818](https://oeis.org/A060818), [A000010](https://oeis.org/A000010).
