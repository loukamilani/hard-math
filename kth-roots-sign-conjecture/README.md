# Signed counts of solutions of $x^k=1$ in symmetric groups: an independent proof of Rivera's Conjecture 1.4, and further results

Status: not peer reviewed. Rivera's Conjecture 1.4 was resolved before this note, by the repository [truth-mines/rivera-permutation-root-parity](https://github.com/truth-mines/rivera-permutation-root-parity) (commit dated 1 December 2026, with a Lean 4 formalisation). This note gives an independent and short proof. It also points out that the result is a special case of a theorem of Kallat that predates the conjecture. Finally, it adds results that are not in that repository (Propositions 5 and 6, and Proposition 3(ii)). Section 6 gives the details.

Throughout, for integers $k\ge 1$ and $c\ge 0$,

$$
T_k(c)=\sum_{\pi\in S_c,\ \pi^k=1}\operatorname{sgn}(\pi),\qquad T_k(0)=1 .
$$

## 1. The conjecture

Source: L. M. Rivera, "On the parity of kth roots of permutations", arXiv:2611.38356v1 [math.CO], 27 November 2026, <https://arxiv.org/abs/2611.38356>. The paper defines $T_k(c)$ as above, as the signed number of solutions of $x^k=1$ in $S_c$, with $S_0$ the trivial group so that $T_k(0)=1$. It then states:

> **Conjecture 1.4.** If $k$ is even, $c \ge 2$ and $T_k(c) = 0$, then $c(c-1) \mid k$.

Why it matters there: by the paper's Theorem 1.1, for even $k$ a permutation with $k$-th roots has as many even as odd $k$-th roots if and only if $T_k(c_1)=0$, where $c_1$ is its number of fixed points. The paper proves the radical version of the conjecture (Corollary 1.3: every prime factor of $c(c-1)$ divides $k$). It also checks the conjecture by computer for $c\le 40$ (Proposition 1.5).

## 2. Results at a glance

| Result | Status | Also found in |
|---|---|---|
| Theorem 1: exact valuation formula, which implies Conjecture 1.4 for every $k\ge1$ | proved (Section 3) | truth-mines `PROOF.md`, Corollary 4.2; a special case of Kallat, Theorem 8.17 |
| Theorem 2: congruence for $T_k(qm+s)$ | proved | its valuation part is truth-mines Theorem 4.1 |
| Proposition 3: reformulation through non-divisors | proved | part (i) is truth-mines Corollary 2.2; part (ii) is new here |
| Corollary 4: the zeros for $c\in\lbrace 2,\dots,7,9,10\rbrace$ | proved | Rivera (by computer, Table 2 caption); truth-mines (formal proof) |
| Proposition 5: the condition $c(c-1)\mid k$ is not sufficient for $T_k(c)=0$ when $8\le c\le 10^7$, $c\ne 9,10$, and for infinitely many $c$ | proved, partly by computer | new here (truth-mines lists the question as open) |
| Proposition 6: Rivera's last remark of Section 6, for $m=2^r$ with $r\le 16$ | proved, partly by computer | new here |
| Conjecture 7: description of all zeros | open, checked for $c\le 40$ and all $k$ | posed earlier in truth-mines `Questions.lean` |

## 3. Proof of the conjecture

### 3.1 Notation

Let $p$ be a prime. Write $v_p$ for the $p$-adic valuation (with $v_p(0)=\infty$) and $\mathbb Z_{(p)}$ for the ring of rationals whose denominator is prime to $p$. For rationals $x,y$ and an integer $t$, possibly negative, we write $x\equiv y \bmod p^{t}\mathbb Z_{(p)}$ when $v_p(x-y)\ge t$.

All power series are formal. For $F\in 1+x\mathbb Q[[x]]$ and $\alpha\in\mathbb Q$ put $F^{\alpha}=\exp(\alpha\log F)$. The binomial series identity gives

$$
F^{\alpha}=\sum_{j\ge0}\binom{\alpha}{j}(F-1)^j .
$$

### 3.2 The generating function

A permutation satisfies $\pi^k=1$ exactly when all its cycle lengths divide $k$, and a $d$-cycle has sign $(-1)^{d-1}$. So the exponential formula gives

$$
\sum_{c\ge0}T_k(c)\frac{z^c}{c!}=\exp\Bigl(\sum_{d\mid k}(-1)^{d-1}\frac{z^d}{d}\Bigr).
$$

Substitute $z=-w$. Since $(-1)^{d-1}(-w)^d=-w^d$, we get

$$
G_k(w):=\sum_{c\ge0}g_c\,w^c=\exp\Bigl(-\sum_{d\mid k}\frac{w^d}{d}\Bigr),\qquad g_c=\frac{(-1)^c\,T_k(c)}{c!}. \qquad (1)
$$

For each prime $\ell$ put $q_\ell=\ell^{v_\ell(k)+1}$. For every $d\ge1$,

$$
d\mid k \iff q_\ell\nmid d\ \text{ for every prime } \ell , \qquad (2)
$$

because both sides say that $v_\ell(d)\le v_\ell(k)$ for every $\ell$.

From now on fix a prime $p$. Put $e=v_p(k)+1$ and $q=q_p=p^{e}$, and define

$$
\varphi(j)=e\,j+v_p(j!)\qquad (j\ge 0).
$$

Then $\varphi(j)-\varphi(j-1)=e+v_p(j)\ge1$, so $\varphi$ is strictly increasing.

### 3.3 Lemma 1 (binomial coefficients)

**Lemma 1.** If $\alpha\in\mathbb Z_{(p)}$, then $\binom{\alpha}{j}\in\mathbb Z_{(p)}$ for every $j\ge0$. Hence $(1-x^n)^{\alpha}\in\mathbb Z_{(p)}[[x]]$ for every $n\ge1$.

*Proof.* Write $\alpha=a/b$ with integers $a,b$ and $p\nmid b$. Then

$$
\binom{\alpha}{j}=\frac{\prod_{i=0}^{j-1}(a-ib)}{b^{j}\,j!}.
$$

Fix $\nu\ge1$. As $b$ is invertible modulo $p^{\nu}$, each block of $p^{\nu}$ consecutive values of $i$ contains exactly one $i$ with $p^{\nu}\mid a-ib$. So at least $\lfloor j/p^{\nu}\rfloor$ indices $i<j$ have this property. Summing over $\nu$, the numerator has valuation at least $\sum_{\nu}\lfloor j/p^{\nu}\rfloor=v_p(j!)$; if a factor is $0$, the coefficient is $0$. $\square$

### 3.4 Lemma 2 (splitting off the prime $p$)

Let $D$ be the set of integers $d\ge1$ such that $q_\ell\nmid d$ for every prime $\ell\ne p$, and put

$$
H(w)=\exp\Bigl(-\sum_{d\in D}\frac{w^d}{d}\Bigr)=\sum_{n\ge0}\eta_n w^n .
$$

**Lemma 2.**
(a) $G_k(w)=H(w)\cdot H(w^{q})^{-1/q}$.
(b) $H\in\mathbb Z_{(p)}[[w]]$ and $H(w)=1-w+O(w^2)$.
(c) $\eta_s=g_s$ for $0\le s<q$.

*Proof.* (a) By (2), $d\mid k$ if and only if $d\in D$ and $q\nmid d$. Multiplying by $q$ does not change $v_\ell$ for $\ell\ne p$. Hence $d\mapsto qd$ is a bijection from $D$ onto the set of multiples of $q$ in $D$. Therefore

$$
\sum_{d\mid k}\frac{w^d}{d}=\sum_{d\in D}\frac{w^d}{d}-\frac1q\sum_{d\in D}\frac{w^{qd}}{d},
$$

that is, $\log G_k(w)=\log H(w)-\tfrac1q\log H(w^q)$. Now exponentiate.

(b) For a finite set $S$ of primes different from $p$ put $Q_S=\prod_{\ell\in S}q_\ell$, with $Q_\emptyset=1$. The $q_\ell$ are pairwise coprime. Hence, for each $d\ge1$ (only finitely many $q_\ell$ are at most $d$),

$$
[d\in D]=\prod_{\ell\ne p}\bigl(1-[q_\ell\mid d]\bigr)=\sum_{S}(-1)^{\lvert S\rvert}\,[Q_S\mid d].
$$

Summing over $d$ gives $\sum_{d\in D}w^d/d=-\sum_S (-1)^{\lvert S\rvert}Q_S^{-1}\log(1-w^{Q_S})$, and so

$$
H(w)=\prod_{S}\bigl(1-w^{Q_S}\bigr)^{(-1)^{\lvert S\rvert}/Q_S}. \qquad (3)
$$

Only finitely many $S$ have $Q_S\le N$. So modulo $w^{N+1}$ the product (3) is finite, and the interchanges of sums above are justified degree by degree. Each exponent $(-1)^{\lvert S\rvert}/Q_S$ lies in $\mathbb Z_{(p)}$ because $p\nmid Q_S$. By Lemma 1 every factor of (3) lies in $\mathbb Z_{(p)}[[w]]$, hence so does $H$. Finally $1\in D$ and every other element of $D$ is at least $2$, so $H=\exp(-w+O(w^2))=1-w+O(w^2)$.

(c) $H(w^q)^{-1/q}=1+O(w^q)$, so by (a) the series $G_k$ and $H$ agree below degree $q$. $\square$

### 3.5 Lemma 3 (the dilated factor)

For $j\ge0$ put

$$
\gamma_j=\frac{\prod_{i=0}^{j-1}(1+iq)}{q^{j}\,j!},
$$

and write $H(x)^{-1/q}=\sum_{m\ge0}h_m x^m$.

**Lemma 3.** $v_p(\gamma_j)=-\varphi(j)$ and $h_0=1$. For $m\ge1$, $h_m\equiv\gamma_m \bmod p^{-\varphi(m-1)}\mathbb Z_{(p)}$; in particular $v_p(h_m)=-\varphi(m)$.

*Proof.* By Lemma 2(b), $H(x)=1-xY(x)$ with $Y\in\mathbb Z_{(p)}[[x]]$ and $Y(0)=1$. Since $(-1)^j\binom{-1/q}{j}=\prod_{i<j}(1/q+i)/j!=\gamma_j$, we get

$$
H(x)^{-1/q}=\sum_{j\ge0}\binom{-1/q}{j}(-xY)^j=\sum_{j\ge0}\gamma_j\,x^j\,Y(x)^j .
$$

Each factor $1+iq$ is $\equiv 1 \bmod p$, so $v_p(\gamma_j)=-ej-v_p(j!)=-\varphi(j)$. The coefficient of $x^m$ is $h_m=\gamma_m+\sum_{j<m}\gamma_j\,[x^{m-j}]Y^j$. Each term with $j<m$ has valuation at least $-\varphi(j)\ge-\varphi(m-1)$. Since $-\varphi(m)<-\varphi(m-1)$, also $v_p(h_m)=-\varphi(m)$. $\square$

### 3.6 Theorem 2 (a congruence)

**Theorem 2.** Let $k\ge1$, $p$ prime, $e=v_p(k)+1$, $q=p^e$. For $m\ge1$ and $0\le s<q$ we have $g_s\in\mathbb Z_{(p)}$ and

$$
g_{qm+s}\equiv\gamma_m\,g_s \pmod{p^{-\varphi(m-1)}\mathbb Z_{(p)}} .
$$

Consequently $v_p(g_{qm+s})\ge-\varphi(m)$. If moreover $v_p(g_s)<e+v_p(m)$, then $v_p(g_{qm+s})=v_p(g_s)-\varphi(m)$, and in particular $T_k(qm+s)\ne0$.

*Proof.* By Lemma 2(a), $G_k(w)=H(w)\sum_i h_i w^{qi}$. Since $s<q$, this gives

$$
g_{qm+s}=\sum_{i=0}^{m}\eta_{q(m-i)+s}\,h_i .
$$

For $i<m$ the term lies in $p^{-\varphi(i)}\mathbb Z_{(p)}\subseteq p^{-\varphi(m-1)}\mathbb Z_{(p)}$, because $\eta_n\in\mathbb Z_{(p)}$ (Lemma 2(b)) and $\varphi$ is increasing. The term $i=m$ is $\eta_s h_m\equiv\eta_s\gamma_m$ by Lemma 3, and $\eta_s=g_s$ by Lemma 2(c); this also shows $g_s\in\mathbb Z_{(p)}$. Finally $v_p(\gamma_m g_s)=v_p(g_s)-\varphi(m)$. This is smaller than $-\varphi(m-1)$ exactly when $v_p(g_s)<\varphi(m)-\varphi(m-1)=e+v_p(m)$. $\square$

In integers: put $c=qm+s$ and $A=c!/(q^m\,m!\,s!)$. Then $A$ is an integer, since $A=\binom{c}{s}\cdot\frac{(qm)!}{(q!)^m m!}\cdot\bigl((q-1)!\bigr)^m$. Multiplying the congruence by $(-1)^{c}c!$ gives

$$
T_k(qm+s)\equiv(-1)^{qm}\,A\,\prod_{i=0}^{m-1}(1+iq)\;T_k(s)\pmod{p^{\,e+v_p(m)+v_p(s!)+v_p(A)}} .
$$

### 3.7 Theorem 1 and the conjecture

**Theorem 1.** Let $k\ge1$, $c\ge2$, and let $p$ be a prime. Put $e=v_p(k)+1$ and $q=p^{e}$. If $q\mid c$ or $q\mid c-1$, then $T_k(c)\ne0$, and with $m=\lfloor c/q\rfloor$

$$
v_p\bigl(T_k(c)\bigr)=m\Bigl(\frac{p^{e}-1}{p-1}-e\Bigr).
$$

*Proof.* Let $n\in\lbrace c-1,c\rbrace$ be the one divisible by $q$. Then $n\ge2$, because $q\ge2$ and $c\ge2$. Put $m=n/q\ge1$ and $s=c-n\in\lbrace 0,1\rbrace$, so that $c=qm+s$ with $s<q$. We have $g_0=T_k(0)=1$ and $g_1=-T_k(1)=-1$, so $v_p(g_s)=0<e+v_p(m)$. Theorem 2 gives $v_p(g_c)=-\varphi(m)$, that is,

$$
v_p\bigl(T_k(c)\bigr)=v_p(c!)-e\,m-v_p(m!).
$$

Since $s\le1$ and $qm+1$ is prime to $p$, Legendre's formula gives

$$
v_p(c!)=v_p\bigl((qm)!\bigr)=\sum_{t=1}^{e}m\,p^{e-t}+\sum_{t>e}\Bigl\lfloor \frac{m}{p^{t-e}}\Bigr\rfloor=m\,\frac{p^e-1}{p-1}+v_p(m!).
$$

Substituting gives the formula. $\square$

**Corollary (Conjecture 1.4, for all positive integers k).** Let $k\ge1$. If $c\ge2$ and $T_k(c)=0$, then $c(c-1)\mid k$.

*Proof.* Suppose $c(c-1)\nmid k$. Since $c$ and $c-1$ are coprime, some $n\in\lbrace c-1,c\rbrace$ does not divide $k$, and $n\ge2$. So some prime $p$ has $v_p(n)\ge v_p(k)+1$, that is, $p^{v_p(k)+1}$ divides $n$. By Theorem 1, $T_k(c)\ne0$. $\square$

Remarks.
1. Evenness of $k$ is not needed. (For odd $k$ every solution of $\pi^k=1$ is an even permutation, so $T_k(c)>0$ anyway.)
2. The zeros of $T_k$ with $c\ge2$ satisfy $c(c-1)\le k$. This gives the finiteness part of Rivera's Corollary 1.3 without Størmer's theorem. It also gives again that for $k=2^a$ the only zero is $c=2$.
3. For $e=1$ the formula says $p\nmid T_k(c)$, which is Rivera's Corollary 1.3 again. For $e\ge2$ it is new information.

### 3.8 The same theorem from Kallat's valuation calculus

A. Kallat, "A p-adic valuation calculus for permutations with restricted cycle lengths", arXiv:2610.40342v1 (29 October 2026), studies

$$
F_A(x)=\exp\Bigl(\sum_{a\in A}\frac{x^a}{a}\Bigr)=\prod_{n\ge1}(1-x^n)^{-c_n}
$$

for a set $A$ of positive integers (his Lemma 8.1), together with a twist $G=F_A W$ where $W\in\mathbb Z_{(p)}[[x]]$. A block is an $n\ge2$ with $v_p(c_n)<0$, and its depth is $-v_p(c_n)$. His Theorem 8.17 (dominant minimal block) reads as follows. Let $m_0$ be the least block and $j_0$ its depth. Assume that every other block $n$ has depth less than $j_0\lfloor n/m_0\rfloor$. Write $N=m_0 m+\nu$ with $0\le\nu<m_0$. Then $[x^{\nu}]G\in\mathbb Z_{(p)}$ and $v_p([x^N]G)\ge-(j_0m+v_p(m!))$, with equality if and only if $p\nmid[x^{\nu}]G$. (His Theorem 8.20 applies it with the twist $W=1/(1-x)$; the proof in his Appendix A.11 works for any $W\in\mathbb Z_{(p)}[[x]]$.)

Take for $A$ the set of non-divisors of $k$, and $W=1-x$. Since $\sum_{d\ge1}w^d/d=-\log(1-w)$, (1) gives $G_k=(1-w)F_A$, so $G=G_k$. Expanding $H(w^q)^{-1/q}$ with (3) turns Lemma 2(a) into an Euler product for $G_k$, with exponent $(-1)^{\lvert S\rvert}/Q_S$ at $n=Q_S$ and exponent $-(-1)^{\lvert S\rvert}/(qQ_S)$ at $n=qQ_S$. These $n$ are pairwise distinct. By uniqueness of the Euler exponents, the blocks of $A$ at $p$ are exactly the numbers $qQ_S$, all of depth $e$. The least block is $q$, and for $S\ne\emptyset$ we have $e<e\,Q_S=e\lfloor qQ_S/q\rfloor$. So Theorem 8.17 applies with least block $q$ and depth $e$. It gives $v_p(g_c)\ge-\varphi(m)$, with equality if and only if $p\nmid g_s$. For $s\in\lbrace 0,1\rbrace$ this is Theorem 1. Kallat's paper predates the conjecture and does not mention $T_k$. Theorem 2 above is slightly finer than what Theorem 8.17 gives for this family: it is a congruence modulo $p^{-\varphi(m-1)}$, with equality under the weaker condition $v_p(g_s)<e+v_p(m)$.

## 4. Further results

### 4.1 Proved

**Remark (unsigned count).** Let $r_k(c)$ be the number of $\pi\in S_c$ with $\pi^k=1$. Then $r_k(c)$ has the same valuation as in Theorem 1 whenever $q\mid c$ or $q\mid c-1$. Indeed $\sum_c r_k(c)w^c/c!=1/G_k(w)=H(w)^{-1}H(w^q)^{1/q}$, where $H^{-1}=1+w+O(w^2)$ is $p$-integral. Also $H(x)^{1/q}=\sum_j\delta_j x^jY^j$, where $\delta_j=\prod_{i<j}(iq-1)/(q^j j!)$ again has valuation $-\varphi(j)$. The proofs of Lemma 3, Theorem 2 and Theorem 1 then apply word for word. (This is also Kallat's Theorem 8.17 with $A$ the set of divisors of $k$ and $W=1$.)

**Remark (Rivera's Theorem 1.2(1)(b)).** Let $p$ be odd with $p\nmid k$, so that $e=1$ and $q=p$. Then $v_p(A)=v_p(s!)=0$. Wilson's theorem gives $(pm)!/(p^m m!)\equiv(-1)^m$, and Lucas' theorem gives $\binom{pm+s}{s}\equiv1$, both modulo $p$. So the integer form of Theorem 2 gives $T_k(pm+s)\equiv T_k(s) \bmod p$. This implies the congruence $T_k(c)\equiv T_k(c-p) \bmod p$ of Rivera's Theorem 1.2(1)(b).

**Proposition 3.** Let $N_k(n)$ be the number of $\pi\in S_n$ none of whose cycle lengths divides $k$. Let $\Sigma_k$ be the set of sums of non-divisors of $k$, including the empty sum $0$. Equivalently, $\Sigma_k$ is the additive monoid generated by the $q_\ell$, since every non-divisor is a multiple of some $q_\ell$. Then for $c\ge1$

$$
(-1)^c\,T_k(c)=N_k(c)-c\,N_k(c-1),
$$

and $N_k(n)>0$ if and only if $n\in\Sigma_k$. Consequently:
(i) if $c\notin\Sigma_k$ and $c-1\notin\Sigma_k$, then $T_k(c)=0$;
(ii) if exactly one of $c$ and $c-1$ lies in $\Sigma_k$, then $T_k(c)\ne0$. Its sign is $(-1)^c$ when $c\in\Sigma_k$, and $(-1)^{c-1}$ otherwise.

*Proof.* Since $\sum_{d\ge1}w^d/d=-\log(1-w)$, (1) gives

$$
G_k(w)=(1-w)\exp\Bigl(\sum_{d\nmid k}\frac{w^d}{d}\Bigr)=(1-w)\sum_{n\ge0}N_k(n)\frac{w^n}{n!},
$$

by the exponential formula. Compare coefficients of $w^c$ and multiply by $c!$. A permutation counted by $N_k(n)$ exists exactly when $n$ is a sum of non-divisors of $k$. Parts (i) and (ii) follow because both $N_k(c)$ and $c\,N_k(c-1)$ are non-negative. $\square$

**Corollary 4.** Let $k$ be even and $c\in\lbrace 2,3,4,5,6,7,9,10\rbrace$. Then $T_k(c)=0$ if and only if $c(c-1)\mid k$. (Rivera states this in the caption of his Table 2 as a result of his computation; the truth-mines repository proves it formally.)

*Proof.* One direction is the Corollary in Section 3.7. Conversely, suppose $c(c-1)\mid k$. For $c\le4$ every integer up to $c$ divides $k$. For the other values of $c$, every non-divisor of $k$ that is at most $c$ lies in the following set:

- $\lbrace 3\rbrace$ for $c=5$, since $20\mid k$;
- $\lbrace 4\rbrace$ for $c=6$, since $30\mid k$;
- $\lbrace 4,5\rbrace$ for $c=7$, since $42\mid k$;
- $\lbrace 5,7\rbrace$ for $c=9$, since $72\mid k$;
- $\lbrace 4,7,8\rbrace$ for $c=10$, since $90\mid k$.

In each case neither $c$ nor $c-1$ is a sum of elements of the set. So $T_k(c)=0$ by Proposition 3(i). $\square$

**Proposition 5 (the divisibility condition is not sufficient).** Let $c\ge8$. Suppose there is a prime power $g=r^b\ge3$ such that $g\nmid c$ and $g\nmid c-1$. Suppose also that there is a prime $p$ with $p\mid c-s$ for some $s\in\lbrace g,g+1\rbrace$ with $s<p$. Fix an integer $L\ge\log_2 c$ and put

$$
k=r^{\,b-1}\prod_{\ell\le c,\ \ell\notin\lbrace p,r\rbrace}\ell^{L},
$$

where $\ell$ runs over primes. Then $k$ is even, $c(c-1)\mid k$, and $p\nmid T_k(c)$; in particular $T_k(c)\ne0$.

*Proof.* We have $c\ne g$ and $c\ne g+1$, because $g\nmid c$ and $g\nmid c-1$. So $c-s$ is a non-zero multiple of $p$. It cannot be negative, since $s<p$. Hence $c\ge s+p$.

Parity of $k$: if $r=2$ then $b\ge2$; if $r$ is odd, then $2\notin\lbrace p,r\rbrace$ because $p>s\ge3$.

Divisibility: for primes $\ell\notin\lbrace p,r\rbrace$, $v_\ell(c(c-1))\le\log_2 c\le L$. For $\ell=r$, the prime $r$ divides at most one of $c$ and $c-1$, and $r^b$ divides neither, so $v_r(c(c-1))\le b-1$. For $\ell=p$, we have $c\equiv s$ and $c-1\equiv s-1 \bmod p$, with $2\le s-1<s<p$, so $p\nmid c(c-1)$.

Now compute $g_s$. Let $d\le s$. Then $d\le g+1<p$, every prime factor of $d$ is at most $c$, and every exponent in $d$ is at most $\log_2 c\le L$. So $d\mid k$ unless $r^b\mid d$, that is, unless $d=g$ (because $2g>g+1$). By (1), modulo $w^{g+2}$,

$$
G_k(w)\equiv\exp\bigl(\log(1-w)+w^g/g\bigr)\equiv(1-w)\bigl(1+w^g/g\bigr).
$$

Hence $g_g=1/g$ and $g_{g+1}=-1/g$. Both are $p$-adic units, because $p>g\ge r$.

Apply Theorem 2 at the prime $p$, where $e=1$ and $q=p$, with $c=pm+s$, $m\ge1$, $s<p$. Since $v_p(g_s)=0<1+v_p(m)$, we get $v_p(g_c)=-m-v_p(m!)=-v_p(c!)$, that is, $v_p(T_k(c))=0$. $\square$

Consequences.
- Such $(g,p)$ exist for every $c$ with $8\le c\le 10^7$ except $c\in\lbrace 9,10,16\rbrace$. This is a computer search, reproduced by `verify.py --suff 10000000`. For $c=16$ take $k=34320=2^4\cdot3\cdot5\cdot11\cdot13$. Then $240\mid k$ and $T_k(16)=332107776000$. This also follows from Proposition 3(ii). Indeed, the non-divisors of $k$ up to $16$ are $7$, $9$ and $14$. So $16=7+9$ lies in $\Sigma_k$ but $15$ does not.
- If $c\ge8$ and $c\equiv2 \bmod 3$, take $g=3$. A suitable $p\ge5$ exists unless $c-4$ and $c-3$ are both of the form $2^a3^b$. The only such consecutive pairs are $(1,2)$, $(2,3)$, $(3,4)$ and $(8,9)$ (Rivera, Section 4). The last gives $c=12\not\equiv 2 \bmod 3$.
- If $c\ge8$, $c\ne10$ and $c\equiv2$ or $3 \bmod 4$, take $g=4$. A suitable $p$ exists unless $c-4$ has no prime factor above $3$ and $c-5$ has none above $5$. By Størmer's theorem the consecutive pairs of $5$-smooth numbers are $(n,n+1)$ with $n\in\lbrace 1,2,3,4,5,8,9,15,24,80\rbrace$ (D. H. Lehmer, Illinois J. Math. 8 (1964); also checked below $10^7$ by `verify.py`). The only resulting $c\ge8$ in these classes is $c=10$.

So, among all $c\le10^7$, the implication that $k$ even and $c(c-1)\mid k$ imply $T_k(c)=0$ holds exactly for $c\in\lbrace 2,\dots,7,9,10\rbrace$. It fails for every $c\ge8$ with $c\equiv 2 \bmod 3$, and for every $c\ge 11$ with $c\equiv2,3 \bmod 4$. For larger $c$ the question remains open only in the classes $c\equiv0,1,4,9 \bmod 12$. This is the open question `SignedRootSufficiencyExactSet` of the truth-mines repository, which proves the two failures $c=8$ and $c=11$.

**Proposition 6 (the last remark of Rivera's Section 6).** Rivera's Theorem 1.9 concerns $m=2^r$ and the proportion $p^A_m(n)$ of $m$-th powers in the alternating group $A_n$. He remarks that numerically, for $m\in\lbrace 2,4,8\rbrace$ and $2j+1\le21$, the equality $p^A_m(2j)=p^A_m(2j+1)$ fails for every $j>m$. We prove the following. Let $m=2^r$ with $1\le r\le16$. Then $p^A_m(2j)\ne p^A_m(2j+1)$ for every $j>m$.

*Proof.* We use the notation of Rivera's Theorem 1.9, renaming two series. Put $f_m(y)=\sum_i y^{im}/(im)!$ and $\tilde f_m(y)=\sum_i (-1)^i y^{im}/(im)!$. Let $O(x)=\prod_{\ell \text{ odd}}(1+x^\ell/\ell)$. Let $E(x)$ be the product of $f_m(x^\ell/\ell)$ over even $\ell$, and $\widetilde E(x)$ the product of $\tilde f_m(x^\ell/\ell)$ over even $\ell$. Let $b_n$ be the coefficient of $x^n$ in $O(x)\,(E(x)-\widetilde E(x))/2$. Rivera's Theorem 1.9 and Step 5 of its proof show that $p^A_m(2j)-p^A_m(2j+1)=2(b_{2j+1}-b_{2j})$ for $j\ge1$.

Step 1 (expansion). Write $\ell=2\lambda$. Then $(E-\widetilde E)/2=\sum_{N\ge1}D_N x^{2mN}$, where

$$
D_N=\sum_{t}\ \prod_{\lambda\ge1}\frac{1}{(2\lambda)^{m t_\lambda}\,(m t_\lambda)!}.
$$

The sum runs over all families $t=(t_1,t_2,\dots)$ of non-negative integers with $\sum_\lambda\lambda t_\lambda=N$ and $\sum_\lambda t_\lambda$ odd.

Step 2 (valuation of $D_N$). Since $m$ is a power of $2$, $v_2((mt)!)=mt-s_2(t)$, where $s_2$ is the binary digit sum. So the term of $t$ has $2$-adic valuation $-2mN+C(t)$, where

$$
C(t)=m\sum_{\lambda\ge2}u(\lambda)\,t_\lambda+\sum_{\lambda\ge1}s_2(t_\lambda),\qquad u(\lambda)=2\lambda-2-v_2(\lambda).
$$

Note that $u(2)=1$, that $u(\lambda)\ge4$ for $\lambda\ge3$, and that $u(\lambda)\ge\lambda/2$ for $\lambda\ge2$. Let $R=\sum_{\lambda\ge2}\lambda t_\lambda$, so that $t_1=N-R$. We use $s_2(a+b)\le s_2(a)+s_2(b)$, $s_2(a)\le a$ and $s_2(a)\le\log_2(a+1)$.

- $N$ odd. The family with $t_1=N$ has $C=s_2(N)$. Any other admissible family has $R\ge2$. Then $C(t)\ge mR/2+s_2(N-R)+1\ge R+s_2(N-R)+1$, which is larger than $s_2(R)+s_2(N-R)\ge s_2(N)$.
- $N$ even. Every admissible family has $R\ge2$, since otherwise $\sum_\lambda t_\lambda=N$ is even. The family with $t_1=N-2$ and $t_2=1$ has $C=m+1+s_2(N-2)$. It is the only admissible family with $U=\sum_{\lambda\ge2}u(\lambda)t_\lambda$ equal to $1$. If $U\ge2$, then $C(t)\ge m+mU/2+s_2(N-R)+1\ge m+R/2+1+s_2(N-R)$. Since $R/2>\log_2(R-1)\ge s_2(R-2)$, this exceeds $m+1+s_2(R-2)+s_2(N-R)\ge m+1+s_2(N-2)$.

So in both cases one family has strictly the smallest valuation, and

$$
v_2(D_N)=-2mN+s_2(N)\ (N\ \text{odd}),\qquad v_2(D_N)=-2mN+m+1+s_2(N-2)\ (N\ \text{even}).
$$

A direct comparison gives $v_2(D_{N-1})-v_2(D_N)\ge m$ for all $N\ge2$. (For odd $N$ the difference is $3m+1+s_2(N-3)-s_2(N)\ge 3m-1$. For even $N$ it is exactly $m$.) Hence $v_2(D_N)\ge v_2(D_M)+m$ whenever $N<M$.

Step 3 (dominant term). Let $\omega_n$ be the coefficient of $x^n$ in $(1-x)O(x)$. These are $2$-integral rationals, and $\omega_1=0$. Then

$$
b_{2j+1}-b_{2j}=\sum_{N\ge1}D_N\,\omega_{2j+1-2mN}.
$$

Since $\omega_1=0$ and $\omega_n=0$ for $n<0$, only $N\le M=\lfloor (j-1)/m\rfloor$ contribute, and $M\ge1$ because $j>m$. Put $i=2j+1-2mM$; it is odd with $3\le i\le 2m+1$. The terms with $N<M$ have valuation at least $v_2(D_M)+m$. The term $N=M$ is $D_M\omega_i$. So if $\omega_i\ne0$ and $v_2(\omega_i)<m$, the difference is non-zero, with valuation $v_2(D_M)+v_2(\omega_i)$.

Step 4 (computation). For every odd $i$ with $3\le i\le 2^{17}+1=131073$, we have $\omega_i\ne0$. Moreover $v_2(\omega_i)<m$ whenever $i\le 2m+1$ and $m$ is a power of $2$; the largest value of $v_2(\omega_i)$ in this range is $17$. This was computed in the ring $\mathbb Z/2^{64}$, which is exact here because all denominators are odd. It was cross-checked against exact rationals for $i\le201$. This covers $m=2^r$ for $1\le r\le16$. For Rivera's cases $m\in\lbrace 2,4,8\rbrace$ only $\omega_3,\dots,\omega_{17}$ are needed. $\square$

Step 4 is the only obstruction for larger $r$. A proof for all $r$ needs the bound $v_2(\omega_i)<m$ for odd $i\le 2m+1$.

### 4.2 Conjectural

**Conjecture 7 (all zeros).** For $k\ge1$ and $c\ge2$, $T_k(c)=0$ if and only if neither $c$ nor $c-1$ lies in $\Sigma_k$.

This question was first recorded as open in the truth-mines repository (`SignedRootUnrepresentabilityCharacterization` in `TruthMines/PermRootParity/Questions.lean`), together with a check for all $k$ and $c\le25$. It implies Conjecture 1.4, because a non-divisor of $k$ lies in $\Sigma_k$. The "if" direction is Proposition 3(i). The "only if" direction holds when exactly one of $c$ and $c-1$ is in $\Sigma_k$ (Proposition 3(ii)). It also holds when some $q_\ell$ divides $c$ or $c-1$ (Theorem 1). What remains is the case where $c$ and $c-1$ both divide $k$ and both are sums of non-divisors of $k$.

The program `verify.py` checks Conjecture 7 for all $k$ when $c\le40$, and for $k\le3000$ when $c\le60$. The second range contains 144 pairs in the remaining case, and $T_k(c)\ne0$ for all of them.

## 5. Reproduce

`verify.py` is a single Python 3 program. It uses exact integers and fractions, plus numpy for one optional check. Run it with

```
python3 verify.py                    # about 1.5 minutes
python3 verify.py --suff 10000000    # Proposition 5 search up to 10^7, about 1.5 minutes
python3 verify.py --quick            # smaller ranges, under half a minute
```

The output of the second command is in `results.txt`. The program prints one line per check and ends with `total failures: 0`. It checks the following.

- $T_k(c)$ from the definition, by enumerating $S_c$ for $c\le8$, against the recurrence obtained by removing the cycle through the point $c$, for all $k\le3000$. It also checks the generating function (1).
- Conjecture 1.4 for all $k\le3000$ (odd $k$ included) and $c\le60$, and the formula of Theorem 1 at all primes $p\le31$ in the same range. Of these 415032 cases, 39862 have non-zero predicted valuation.
- Conjecture 1.4 and Theorem 1 for every $k\ge1$ when $c\le40$. This uses the fact that $T_k(c)$ only depends on $\gcd(k,\operatorname{lcm}(1,\dots,c))$, so it suffices to run over the 36864 divisors of $\operatorname{lcm}(1,\dots,40)$. The same run reproduces Rivera's Table 2 and checks Corollary 4.
- Theorem 2 in integer form at all primes $p\le31$ for $k\le3000$ and $c\le60$ (1417421 cases), and in rational form on a sample.
- Lemmas 1, 2 and 3 as identities of truncated power series up to degree 48, for 40 values of $k$ and $p\in\lbrace 2,3,5,7\rbrace$. This includes the product formula (3). It also checks that the blocks of the non-divisors of $k$ in Kallat's sense are exactly the $qQ_S$, all of depth $e$.
- Proposition 3 for $k\le3000$; Conjecture 7 in the ranges above.
- Proposition 5: the construction for $8\le c\le60$, computing $T_k(c)$ directly; the value at $c=16$; the certificate search; and the two infinite families.
- Proposition 6: the differences for $m\in\lbrace 2,4,8\rbrace$ and $2j+1\le61$ from exact series, and the formula for $v_2(D_N)$ for $m\le32$ and $N\le22$. It checks Rivera's Theorem 1.9 by brute force for $n\le8$. It also computes $\omega_i$ for odd $i\le131073$ in $\mathbb Z/2^{64}$ (numpy).

## 6. Prior work and context

- L. M. Rivera, arXiv:2611.38356v1, 27 November 2026 (version 1 only on 2 December 2026). The source of Conjecture 1.4. It contains Theorems 1.1, 1.2 and 1.9, Corollary 1.3 and Proposition 1.5, cited above.
- First resolution of the conjecture: the repository [truth-mines/rivera-permutation-root-parity](https://github.com/truth-mines/rivera-permutation-root-parity), previously at `tomato414941/rivera-permutation-root-parity`. Its single commit `710d003` is dated 1 December 2026, and the repository was archived on 2 December 2026. It was extracted from [tomato414941/truth-mines](https://github.com/tomato414941/truth-mines), whose commits on `TruthMines/PermRootParity` are dated 1 December 2026. It contains a Lean 4 formalisation, which it describes as free of `sorry`. It also contains a human-readable `PROOF.md`, and says the work is AI-assisted and not peer reviewed. We read its `PROOF.md` and README but did not build or run its code.
  - Its proof factors the generating function with the Artin–Hasse exponential. It proves $p$-integrality of one factor with Dwork's lemma, in three sign regimes, and then uses the same dominant-term argument. It obtains the same valuation formula (its Corollary 4.2), and the valuation part of our Theorem 2 (its Theorem 4.1).
  - It also contains Proposition 3(i), Corollary 4, the zeros for $k=2^a$ and $k=2^a3^b$, and the failures of sufficiency at $(k,c)=(56,8)$ and $(110,11)$.
  - Our proof was found independently. It replaces the Artin–Hasse and Dwork arguments by the inclusion–exclusion product (3) and Lemma 1, and avoids sign regimes by the substitution $z=-w$.
  - Proposition 3(ii), Proposition 5 (beyond those two examples) and Proposition 6 are not in that repository. Conjecture 7 and the question addressed by Proposition 5 are recorded there as open.
- A. Kallat, "A p-adic valuation calculus for permutations with restricted cycle lengths", arXiv:2610.40342v1, 29 October 2026. As shown in Section 3.8, Theorem 1 is the case of his Theorem 8.17 with $A$ the non-divisors of $k$ and twist $W=1-x$, once the blocks have been computed (our Lemma 2). His paper predates the conjecture and does not mention it; neither Rivera nor the truth-mines repository cites it. We read the proof of his Theorem 8.17 (Appendix A.11) and found it correct; our proof does not depend on it.
- A. Kallat, "Universal shift congruences for weighted permutation sequences", arXiv:2610.15849v1, 11 October 2026: related congruences, not used here.
- The truth-mines repository also cites H. Ishihara, H. Ochiai, Y. Takegahara and T. Yoshida, Annals of Combinatorics 5 (2001), 197–210, for Artin–Hasse and Dwork methods for unsigned counts of solutions of $x^p=1$. We have not consulted that paper.
- Search for other resolutions, on 2 December 2026. We ran arXiv API queries (for "roots of permutations", "kth roots", "root enumerator", Rivera, Størmer with permutations, and "solutions of x^k") and web searches. These returned only the source paper and older background. We also checked six GitHub projects that track new conjectures, using shallow read-only copies at their latest commits:
  - `the-omega-institute/trureturing` (2 December 2026);
  - `lefttosolve2/open-math-agents` (2 December 2026);
  - `Estereg/math-results` (2 December 2026);
  - `Repla09/solved-conjectures` (27 November 2026);
  - `s66lem/conjectures` (30 November 2026);
  - `study8677/obscure-conjectures` (29 November 2026).

  None of them mentions arXiv:2611.38356 or the conjecture. Our searches did not find the truth-mines repository; it was found separately.
- Novelty: the conjecture itself was resolved before this note. We found no earlier proof of Propositions 5 and 6, or of Proposition 3(ii).

## 7. Status

- Not peer reviewed. The proofs in Sections 3 and 4.1 are complete as written. Proposition 5 for $c\le10^7$ and Proposition 6 depend on the computations in `verify.py`, and Proposition 5's second infinite family also uses the classical list of consecutive $5$-smooth pairs.
- Computer checks, all exact: the ranges listed in Section 5, with output in `results.txt`.
- Prepared with assistance from Claude (Anthropic), which wrote the proofs and the verification program and refereed an earlier draft. A human mathematician has not yet checked them.
