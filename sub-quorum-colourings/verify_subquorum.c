/*
 * verify_subquorum.c -- exhaustive check of the statements in README.md
 * about sub-quorum colourings and complements.
 *
 * Build:  gcc -O2 -o verify_subquorum verify_subquorum.c -lm
 * Run:    ./verify_subquorum 8 > results_n8.txt
 *
 * Needs `nauty-geng` (nauty) on the PATH; all graphs of order n (connected
 * or not, up to isomorphism) are read from `nauty-geng -q n` in graph6.
 *
 * Definitions (Ma, Sahbi, Zhang, arXiv:2609.25128, Def. 2.2): a sub-quorum
 * colouring of G is an onto partial map f: V -> {1..k}; with S = dom(f),
 * every v in S must satisfy
 *     2 * |{u in N[v] cap S : f(u) = f(v)}|  >=  |N[v] cap S|.
 * psi(G) = psi_sq(G) is the largest such k.
 *
 * psi is computed exactly by two independent methods:
 *  (M1) enumerate every partial partition of V (restricted growth strings
 *       with an "uncoloured" symbol; Bell(n+1) of them) and test the
 *       definition directly;
 *  (M2) for every S, dynamic programming over subsets of S for the maximum
 *       number of classes in a partition of S into classes that satisfy
 *       the quorum condition relative to S  (only for n <= M2MAX).
 *
 * Everything is integer arithmetic except the first-moment check of
 * Theorem 5 for large n, which uses lgamma in long double and reports the
 * worst margin.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define MAXN 9
#define M2MAX 8   /* method M2 and the set-level check of Theorem 1 only up to this order */
typedef unsigned int u32;
#define PC(x) __builtin_popcount(x)

static int n;
static u32 FULL;

/* ---------- partial partitions (method M1) ---------- */
static int nparts;
static unsigned char *pk;   /* number of classes            */
static u32 *pS;             /* coloured set                 */
static u32 *pcls;           /* classes, MAXN slots each     */
static int cap;

static void gen(int v, int *lab, int maxl) {
    if (v == n) {
        if (nparts == cap) {
            cap = cap ? 2 * cap : 1024;
            pk = realloc(pk, cap);
            pS = realloc(pS, cap * sizeof(u32));
            pcls = realloc(pcls, (size_t)cap * MAXN * sizeof(u32));
        }
        u32 *c = pcls + (size_t)nparts * MAXN;
        memset(c, 0, MAXN * sizeof(u32));
        u32 S = 0;
        for (int i = 0; i < n; i++)
            if (lab[i]) { c[lab[i] - 1] |= 1u << i; S |= 1u << i; }
        pk[nparts] = (unsigned char)maxl;
        pS[nparts] = S;
        nparts++;
        return;
    }
    for (int l = 0; l <= maxl + 1; l++) {
        lab[v] = l;
        gen(v + 1, lab, l > maxl ? l : maxl);
    }
}

/* closed-neighbourhood masks */
static int class_ok(const u32 *N, u32 C, u32 S) {
    for (u32 r = C; r; r &= r - 1) {
        int v = __builtin_ctz(r);
        if (2 * PC(N[v] & C) < PC(N[v] & S)) return 0;
    }
    return 1;
}

/* M1: kappa[S] = max number of colours of a sub-quorum colouring with
   domain exactly S; returns psi = max_S kappa[S]. */
static int psi_m1(const u32 *A, int *kappa) {
    u32 N[MAXN];
    for (int v = 0; v < n; v++) N[v] = A[v] | (1u << v);
    for (u32 S = 0; S <= FULL; S++) kappa[S] = 0;
    int best = 0;
    for (int i = 0; i < nparts; i++) {
        int k = pk[i];
        if (k <= kappa[pS[i]]) continue;
        const u32 *c = pcls + (size_t)i * MAXN;
        int ok = 1;
        for (int j = 0; j < k && ok; j++) ok = class_ok(N, c[j], pS[i]);
        if (ok) { kappa[pS[i]] = k; if (k > best) best = k; }
    }
    return best;
}

/* M2: independent DP. */
static int psi_m2(const u32 *A, int *kappa) {
    u32 N[MAXN];
    for (int v = 0; v < n; v++) N[v] = A[v] | (1u << v);
    static int bestU[1 << MAXN];
    int best = 0;
    for (u32 S = 0; S <= FULL; S++) {
        /* best partition of subsets U of S into classes valid w.r.t. S */
        bestU[0] = 0;
        /* iterate submasks of S in increasing numeric order */
        for (u32 U = 0;; U = (U - S) & S) {
            if (U) {
                u32 low = U & (~U + 1);
                u32 rest = U & ~low;
                int b = -1000;
                /* C = low + any submask of rest */
                for (u32 X = rest;; X = (X - 1) & rest) {
                    u32 C = X | low;
                    if (class_ok(N, C, S)) {
                        int val = 1 + bestU[U & ~C];
                        if (val > b) b = val;
                    }
                    if (X == 0) break;
                }
                bestU[U] = b;
            }
            if (U == S) break;
        }
        kappa[S] = S ? bestU[S] : 0;
        if (kappa[S] > best) best = kappa[S];
    }
    return best;
}

/* ---------- other invariants ---------- */
static int is_forest(const u32 *A, u32 S) {
    int e = 0;
    for (u32 r = S; r; r &= r - 1) e += PC(A[__builtin_ctz(r)] & S);
    e /= 2;
    int comp = 0;
    u32 left = S;
    while (left) {
        u32 fr = left & (~left + 1), seen = fr;
        while (fr) {
            u32 nf = 0;
            for (u32 r = fr; r; r &= r - 1) nf |= A[__builtin_ctz(r)] & S;
            nf &= ~seen;
            seen |= nf;
            fr = nf;
        }
        left &= ~seen;
        comp++;
    }
    return e == PC(S) - comp;
}

typedef struct {
    int alpha, beta2, forest; /* largest independent, 2-independent, induced forest */
    long fracL;               /* max_S sum min(L, 2L/(d_S+1)), L = 2520 */
} Inv;
#define LCM 2520L

static unsigned char isD[2][1 << MAXN], isP[2][1 << MAXN];

static void invariants(const u32 *A, Inv *iv, int side) {
    iv->alpha = iv->beta2 = iv->forest = 0;
    iv->fracL = 0;
    u32 N[MAXN];
    for (int v = 0; v < n; v++) N[v] = A[v] | (1u << v);
    for (u32 S = 0; S <= FULL; S++) {
        int maxd = 0, indep = 1, nbig = 0;
        long fr = 0;
        for (u32 r = S; r; r &= r - 1) {
            int v = __builtin_ctz(r), d = PC(A[v] & S);
            if (d > maxd) maxd = d;
            if (d) indep = 0;
            if (d > 1) nbig++;
            fr += (d <= 1) ? LCM : 2 * LCM / (d + 1);
        }
        int s = PC(S);
        if (indep && s > iv->alpha) iv->alpha = s;
        isD[side][S] = (maxd <= 1);
        if (maxd <= 1 && s > iv->beta2) iv->beta2 = s;
        if (fr > iv->fracL) iv->fracL = fr;
        if (s > iv->forest && is_forest(A, S)) iv->forest = s;
        /* structural type-P set: an edge cd of G[S] with d_S(c), d_S(d) <= 3
           and every other vertex of S of degree <= 1 */
        int P = 0;
        if (nbig <= 2 && maxd <= 3) {
            for (u32 r = S; r && !P; r &= r - 1) {
                int c = __builtin_ctz(r);
                for (u32 t = A[c] & S & ~((2u << c) - 1); t && !P; t &= t - 1) {
                    int d = __builtin_ctz(t);
                    int ok = 1;
                    for (u32 q = S & ~(1u << c) & ~(1u << d); q; q &= q - 1)
                        if (PC(A[__builtin_ctz(q)] & S) > 1) { ok = 0; break; }
                    if (ok) P = 1;
                }
            }
        }
        isP[side][S] = (unsigned char)P;
        /* cross-check: P holds iff some adjacent pair {c,d} plus singletons
           is a valid sub-quorum colouring with domain S */
        int Pcol = 0;
        for (u32 r = S; r && !Pcol; r &= r - 1) {
            int c = __builtin_ctz(r);
            for (u32 t = A[c] & S & ~((2u << c) - 1); t && !Pcol; t &= t - 1) {
                int d = __builtin_ctz(t);
                u32 C = (1u << c) | (1u << d);
                int ok = class_ok(N, C, S);
                for (u32 q = S & ~C; q && ok; q &= q - 1)
                    ok = class_ok(N, q & (~q + 1), S);
                if (ok) Pcol = 1;
            }
        }
        if (Pcol != P) { fprintf(stderr, "type-P description mismatch\n"); exit(1); }
        /* and D holds iff the all-singleton colouring of S is valid */
        int Dcol = 1;
        for (u32 q = S; q && Dcol; q &= q - 1) Dcol = class_ok(N, q & (~q + 1), S);
        if (Dcol != isD[side][S]) { fprintf(stderr, "type-D mismatch\n"); exit(1); }
    }
}

static int is_P4(const u32 *A, u32 I) {
    int deg[4], k = 0, e = 0;
    if (PC(I) != 4) return 0;
    for (u32 r = I; r; r &= r - 1) { int d = PC(A[__builtin_ctz(r)] & I); deg[k++] = d; e += d; }
    if (e != 6) return 0;
    int ones = 0, twos = 0;
    for (int i = 0; i < 4; i++) { if (deg[i] == 1) ones++; else if (deg[i] == 2) twos++; }
    return ones == 2 && twos == 2 && is_forest(A, I); /* tree, max degree 2 */
}

/* Certificates of Theorem 3.  Returns bit 1 = D, 2 = P, 4 = Q.
   *badQ counts type-Q certificates whose intersection does not induce P4. */
static int certificates(const u32 *A, long *badQ) {
    int types = 0;
    for (u32 S = 0; S <= FULL; S++) {
        if (!isD[0][S] && !isP[0][S]) continue;
        u32 R = FULL & ~S;
        /* X = S cap T, |X| in {2,3,4} */
        for (u32 X = S;; X = (X - 1) & S) {
            int x = PC(X);
            if (x >= 2 && x <= 4) {
                u32 T = R | X;
                if (x == 2 && isD[0][S] && isD[1][T]) types |= 1;
                if (x == 3 && ((isD[0][S] && isP[1][T]) || (isP[0][S] && isD[1][T]))) types |= 2;
                if (x == 4 && isP[0][S] && isP[1][T]) {
                    types |= 4;
                    if (!is_P4(A, X)) (*badQ)++;
                }
            }
            if (X == 0) break;
        }
    }
    return types;
}

static int parse_g6(const char *s, u32 *A) {
    int nn = s[0] - 63;
    for (int i = 0; i < nn; i++) A[i] = 0;
    int bit = 0;
    const char *p = s + 1;
    for (int j = 1; j < nn; j++)
        for (int i = 0; i < j; i++) {
            int byte = p[bit / 6] - 63;
            if (byte >> (5 - bit % 6) & 1) { A[i] |= 1u << j; A[j] |= 1u << i; }
            bit++;
        }
    return nn;
}

static void complement(const u32 *A, u32 *B) {
    for (int v = 0; v < n; v++) B[v] = FULL & ~A[v] & ~(1u << v);
}

static int kapA[1 << MAXN], kapB[1 << MAXN], kap2[1 << MAXN];

static void setn(int nn) {
    n = nn;
    FULL = (1u << n) - 1;
    nparts = 0;
    int lab[MAXN];
    gen(0, lab, 0);
}

static int psi_of(const u32 *A) { return psi_m1(A, kap2); }

static long failures = 0;
#define CHECK(cond, ...) do { if (!(cond)) { failures++; printf("FAIL: " __VA_ARGS__); printf("\n"); } } while (0)

static void report_graph(const char *name, const u32 *A) {
    u32 B[MAXN];
    complement(A, B);
    Inv a, b;
    invariants(A, &a, 0);
    invariants(B, &b, 1);
    long bad = 0;
    int t = certificates(A, &bad);
    int p = psi_m1(A, kapA), q = psi_m1(B, kapB);
    printf("  %-22s n=%d psi(G)=%d psi(co-G)=%d sum-n=%d beta2+beta2co=%d  certificate types:%s%s%s%s\n",
           name, n, p, q, p + q - n, a.beta2 + b.beta2,
           (t & 1) ? " D" : "", (t & 2) ? " P" : "", (t & 4) ? " Q" : "", t ? "" : " none");
}

int main(int argc, char **argv) {
    int maxn = argc > 1 ? atoi(argv[1]) : 8;
    if (maxn < 1 || maxn > MAXN) { fprintf(stderr, "1 <= maxn <= %d\n", MAXN); return 1; }
    printf("verify_subquorum: all graphs of order 1..%d from nauty-geng\n\n", maxn);
    printf("Table: n, #graphs, #extremal (psi(G)+psi(coG)=n+2), extremal with certificate D/P/Q only-D/only-P/only-Q,\n"
           "       min sum m(n), max product, min(alpha+omega), min(f+fco)\n");

    for (int nn = 1; nn <= maxn; nn++) {
        setn(nn);
        char cmd[64], line[256];
        snprintf(cmd, sizeof cmd, "nauty-geng -q %d", nn);
        FILE *fp = popen(cmd, "r");
        if (!fp) { perror("popen"); return 1; }
        long ng = 0, next = 0, cD = 0, cP = 0, cQ = 0, oD = 0, oP = 0, oQ = 0, badQ = 0, m2checked = 0;
        int msum = 1 << 30, maxprod = 0, minAO = 1 << 30, minFF = 1 << 30;
        int attained[MAXN + 3];
        memset(attained, 0, sizeof attained);
        while (fgets(line, sizeof line, fp)) {
            line[strcspn(line, "\r\n")] = 0;
            if (!line[0]) continue;
            u32 A[MAXN], B[MAXN];
            if (parse_g6(line, A) != nn) { fprintf(stderr, "bad graph6\n"); return 1; }
            complement(A, B);
            ng++;
            int p = psi_m1(A, kapA), q = psi_m1(B, kapB);
            if (nn <= M2MAX) {
                int p2 = psi_m2(A, kap2);
                CHECK(p2 == p, "M1/M2 disagree on %s", line);
                for (u32 S = 0; S <= FULL; S++) CHECK(kap2[S] == kapA[S], "kappa disagree %s", line);
                m2checked++;
            }
            Inv a, b;
            invariants(A, &a, 0);
            invariants(B, &b, 1);
            int sum = p + q;
            /* Theorem 1 (and its set-level form) */
            CHECK(sum <= nn + 2, "Thm1 %s", line);
            if (nn <= M2MAX)
            for (u32 S = 0; S <= FULL; S++)
                for (u32 T = 0; T <= FULL; T++)
                    if (kapA[S] + kapB[T] > PC(S | T) + 2) { CHECK(0, "Thm1 set-level %s", line); S = FULL; break; }
            /* basic facts used in the proofs */
            if (nn >= 2) CHECK(p >= 2 && q >= 2, "psi>=2 %s", line);
            CHECK(a.beta2 <= p && b.beta2 <= q, "beta2<=psi %s", line);
            /* Theorem 4 */
            CHECK((long)p * LCM <= a.fracL && (long)q * LCM <= b.fracL, "Thm4 fractional %s", line);
            CHECK(p <= a.forest && q <= b.forest, "Thm4 forest %s", line);
            CHECK(a.forest <= 2 * a.alpha && b.forest <= 2 * b.alpha, "Thm4 2alpha %s", line);
            /* Theorem 3 */
            int t = certificates(A, &badQ);
            int ext = (sum == nn + 2);
            if (nn >= 2) CHECK(ext == (t != 0), "Thm3 equivalence %s (sum=%d types=%d)", line, sum, t);
            if (nn >= 2) CHECK(((t & 1) != 0) == (a.beta2 + b.beta2 == nn + 2), "Thm3 type D <=> beta2 sum %s", line);
            if (ext) {
                next++;
                if (t & 1) cD++;
                if (t & 2) cP++;
                if (t & 4) cQ++;
                if (t == 1) oD++;
                if (t == 2) oP++;
                if (t == 4) oQ++;
                attained[p] = 1;
            }
            /* Theorem 2 / 5 data */
            if (p * q > maxprod) maxprod = p * q;
            if (sum < msum) msum = sum;
            int ao = a.alpha + b.alpha; /* alpha(G)+omega(G) */
            if (ao < minAO) minAO = ao;
            if (a.forest + b.forest < minFF) minFF = a.forest + b.forest;
            /* Theorem 5 lower bound per graph: sum >= alpha + omega */
            CHECK(sum >= ao, "sum>=alpha+omega %s", line);
        }
        pclose(fp);
        printf("n=%d graphs=%ld extremal=%ld  D=%ld P=%ld Q=%ld onlyD=%ld onlyP=%ld onlyQ=%ld  m(n)=%d maxprod=%d minAlphaOmega=%d minForestSum=%d  [M2 cross-check on %ld graphs]\n",
               nn, ng, next, cD, cP, cQ, oD, oP, oQ, msum, maxprod, minAO, minFF, m2checked);
        CHECK(badQ == 0, "type-Q certificate without induced P4 (n=%d, %ld)", nn, badQ);
        if (nn >= 2) {
            /* Theorem 2 */
            for (int k = 0; k <= nn + 2; k++) {
                int should = (k >= 2 && k <= nn);
                CHECK(attained[k] == should, "Thm2 attained pairs n=%d k=%d", nn, k);
            }
            CHECK(maxprod == (nn + 2) * (nn + 2) / 4, "Thm2 max product n=%d", nn);
            for (int aa = 2; aa <= nn; aa++) {      /* G = K_a + (n-a) K_1 */
                u32 A[MAXN] = {0};
                for (int i = 0; i < aa; i++) A[i] = ((1u << aa) - 1) & ~(1u << i);
                u32 B[MAXN];
                complement(A, B);
                int p = psi_of(A), q = psi_of(B);
                CHECK(p == nn - aa + 2 && q == aa, "Thm2 family K_%d+%dK_1", aa, nn - aa);
            }
            /* Theorem 5 */
            int lo = (int)floor(log2((double)nn)) + 1;
            int s1 = (int)ceil(2.0 * log2(exp(1.0) * nn));
            CHECK(lo <= msum && msum <= 2 * s1, "Thm5 bounds n=%d", nn);
            CHECK(minAO <= msum && msum <= minFF && minFF <= 2 * minAO, "Thm5 chain n=%d", nn);
        }
    }

    /* Theorem 5: first-moment inequality 2 C(n,s) (s+1)^(s-1) 2^(-s(s-1)/2) < 1,
       s = ceil(2 log2(e n)) + 1, checked in log2 for 2 <= n <= 10^6 */
    {
        long double worst = -1e9L;
        long worstn = 0;
        for (long nn = 2; nn <= 1000000; nn++) {
            long double L = 2.0L * log2l(expl(1.0L) * nn);
            long s = (long)ceill(L) + 1;
            if (s > nn) continue; /* C(n,s) = 0: no s-set at all */
            long double lb = 1.0L + (lgammal(nn + 1.0L) - lgammal(s + 1.0L) - lgammal(nn - s + 1.0L)) / logl(2.0L)
                             + (s - 1) * log2l((long double)s + 1) - (long double)s * (s - 1) / 2.0L;
            if (lb > worst) { worst = lb; worstn = nn; }
            CHECK(lb < 0, "Thm5 first moment n=%ld", nn);
        }
        printf("\nTheorem 5 first-moment check, 2 <= n <= 10^6: largest log2(expected bad count) = %.4Lf at n=%ld (must be < 0)\n",
               worst, worstn);
        printf("Small n: n, s = ceil(2 log2(en))+1, upper bound 2(s-1), trivial bound n+2\n");
        for (int nn = 2; nn <= 16; nn++) {
            int s = (int)ceil(2.0 * log2(exp(1.0) * nn)) + 1;
            printf("  n=%2d s=%2d 2(s-1)=%2d n+2=%2d\n", nn, s, 2 * (s - 1), nn + 2);
        }
    }

    /* Examples named in the README */
    printf("\nExamples:\n");
    {
        setn(6);
        u32 A[MAXN] = {0};
        int e[5][2] = {{0, 1}, {0, 2}, {0, 3}, {1, 4}, {1, 5}}; /* double star S_{2,2} */
        for (int i = 0; i < 5; i++) { A[e[i][0]] |= 1u << e[i][1]; A[e[i][1]] |= 1u << e[i][0]; }
        report_graph("double star S_{2,2}", A);
        const char *g6[] = {"G?o}X{", "F?rF_"};
        for (int i = 0; i < 2; i++) {
            u32 B[MAXN];
            setn(g6[i][0] - 63);
            parse_g6(g6[i], B);
            report_graph(g6[i], B);
        }
        for (int nn = 2; nn <= 8; nn++) {
            setn(nn);
            u32 K[MAXN], E[MAXN] = {0};
            for (int i = 0; i < nn; i++) K[i] = FULL & ~(1u << i);
            if (psi_of(K) != 2 || psi_of(E) != nn) { CHECK(0, "K_n / empty graph n=%d", nn); }
        }
        printf("  psi(K_n) = 2 and psi(empty graph) = n checked for 2 <= n <= 8\n");
    }

    printf("\nTOTAL FAILURES: %ld\n", failures);
    return failures != 0;
}
