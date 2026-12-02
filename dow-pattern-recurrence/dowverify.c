/*
 * dowverify.c -- self-contained verification for
 *   "Leximin double occurrence words with pattern recurrence index 2"
 *   (Conjecture 6.1 of Cohen-Rider, Riehl, Wang Hu, arXiv:2612.00880)
 *
 * Words: a DOW of size n is an array of 2n symbols 0..n-1, each occurring twice.
 * A leximin DOW is one whose symbols first occur in the order 0,1,...,n-1.
 * A reduction removes two disjoint factors X (earlier) and Y (later) with
 * Y = X (repeat) or Y = reverse(X) (return); PI(w) is the least number of
 * reductions taking w to the empty word.  Everything below is computed
 * straight from these definitions.
 *
 * Part A  exhaustive: every leximin DOW of size n <= NA, classify PI as 1,2,3,>=4.
 * Part B  generation: PI<=k words of size n <= NB (k<=3) as exact sets, built by
 *         inverting reductions (inserting X..Y into PI<=k-1 words).
 * Part C  pattern sum: all collapsed diagrams D on t<=4 chords with size classes
 *         (1 or >=2) and types; validity and PI<=2 decided on explicit
 *         expansions with big bundles of size 2 AND of size 3 (must agree);
 *         the resulting count of size vectors is compared with the cubic.
 * Part D  random tests of the stability lemma (exact PI by subset DP).
 * Part E  formulas: cubic for k=2, sextic for k=3, against A and B.
 *
 * Build: gcc -O2 -o dowverify dowverify.c      Run: ./dowverify [NA] [NB] [TRIALS]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXL 64
typedef unsigned __int128 u128;

/* ---------- basic word operations ---------- */
static void partners(const int *w, int L, int *pt) {
    int last[64];
    for (int i = 0; i < 64; i++) last[i] = -1;
    for (int i = 0; i < L; i++) {
        int s = w[i];
        if (last[s] < 0) last[s] = i;
        else { pt[i] = last[s]; pt[last[s]] = i; }
    }
}
/* w (a DOW) is a repeat word aa or a return word a a^R (or empty) */
static int is_rr(const int *w, int L) {
    if (L == 0) return 1;
    int h = L / 2, rep = 1, ret = 1;
    for (int t = 0; t < h; t++) {
        if (w[h + t] != w[t]) rep = 0;
        if (w[h + t] != w[h - 1 - t]) ret = 0;
        if (!rep && !ret) return 0;
    }
    return 1;
}
/* Enumerate all reductions of w.  For each, build the reduced word and call cb;
   stop early (return 1) if cb returns 1.  X consists of left endpoints only,
   so we extend X while its letters are left endpoints. */
typedef int (*redcb)(const int *w1, int L1, void *ctx);
static int for_each_reduction(const int *w, int L, redcb cb, void *ctx) {
    int pt[MAXL], w1[MAXL];
    partners(w, L, pt);
    for (int i = 0; i < L; i++) {
        for (int m = 1; i + m <= L; m++) {
            if (pt[i + m - 1] < i + m - 1) break;          /* X must be first occurrences */
            for (int typ = 0; typ < (m == 1 ? 1 : 2); typ++) {
                int j = typ == 0 ? pt[i] : pt[i + m - 1];
                if (j < i + m || j + m > L) continue;
                int ok = 1;
                for (int t = 0; t < m && ok; t++)
                    if (w[j + t] != (typ == 0 ? w[i + t] : w[i + m - 1 - t])) ok = 0;
                if (!ok) continue;
                int L1 = 0;
                for (int a = 0; a < L; a++)
                    if (!((a >= i && a < i + m) || (a >= j && a < j + m))) w1[L1++] = w[a];
                if (cb(w1, L1, ctx)) return 1;
            }
        }
    }
    return 0;
}
static int pi_le(const int *w, int L, int k);
static int cb_pile(const int *w1, int L1, void *ctx) { return pi_le(w1, L1, *(int *)ctx); }
static int pi_le(const int *w, int L, int k) {      /* PI(w) <= k ? */
    if (L == 0) return 1;
    if (k <= 0) return 0;
    if (k == 1) return is_rr(w, L);
    int km1 = k - 1;
    return for_each_reduction(w, L, cb_pile, &km1);
}
static int pi_class(const int *w, int L, int kmax) { /* returns PI if <= kmax, else kmax+1 */
    for (int k = 1; k <= kmax; k++) if (pi_le(w, L, k)) return k;
    return kmax + 1;
}

/* ---------- exact PI by DP over subsets of symbols ---------- */
static int dp_n, dp_L, dp_w[MAXL];
static signed char *dp_memo;
static int pi_mask(unsigned mask);
typedef struct { int best; } dpctx;
static int cb_dp(const int *w1, int L1, void *ctx) {
    dpctx *c = ctx;
    unsigned m = 0;
    for (int a = 0; a < L1; a++) m |= 1u << w1[a];
    int v = pi_mask(m);
    if (v < c->best) c->best = v;
    return 0;
}
static int pi_mask(unsigned mask) {
    if (mask == 0) return 0;
    if (dp_memo[mask] >= 0) return dp_memo[mask];
    int w1[MAXL], L1 = 0;
    for (int a = 0; a < dp_L; a++) if (mask >> dp_w[a] & 1) w1[L1++] = dp_w[a];
    dpctx c = { 1000 };
    for_each_reduction(w1, L1, cb_dp, &c);
    dp_memo[mask] = (signed char)(1 + c.best);
    return 1 + c.best;
}
static int pi_exact(const int *w, int L) {
    dp_n = L / 2; dp_L = L; memcpy(dp_w, w, sizeof(int) * L);
    size_t S = (size_t)1 << dp_n;
    dp_memo = realloc(dp_memo, S);
    memset(dp_memo, -1, S);
    return pi_mask((1u << dp_n) - 1);
}

/* ---------- twins and bundles ---------- */
/* comp[s] = bundle id of symbol s, returns number of bundles; btype[b] = 0 cross, 1 nest, -1 singleton */
static int bundles(const int *w, int L, int *comp, int *btype) {
    int n = L / 2, lp[32], rp[32], par[32];
    for (int s = 0; s < n; s++) lp[s] = -1;
    for (int i = 0; i < L; i++) { if (lp[w[i]] < 0) lp[w[i]] = i; else rp[w[i]] = i; }
    for (int s = 0; s < n; s++) par[s] = s;
    int ty[32];
    for (int s = 0; s < n; s++) ty[s] = -1;
    for (int x = 0; x < n; x++) for (int y = x + 1; y < n; y++) {
        int dl = lp[x] - lp[y], dr = rp[x] - rp[y];
        if ((dl == 1 || dl == -1) && (dr == 1 || dr == -1)) {
            int t = (dl == dr) ? 0 : 1;
            int a = x, b = y;
            while (par[a] != a) a = par[a];
            while (par[b] != b) b = par[b];
            if (a != b) par[a] = b;
            ty[x] = ty[x] < 0 ? t : (ty[x] == t ? t : 9);
            ty[y] = ty[y] < 0 ? t : (ty[y] == t ? t : 9);
        }
    }
    int id[32], nb = 0;
    for (int s = 0; s < n; s++) id[s] = -1;
    for (int s = 0; s < n; s++) {
        int a = s; while (par[a] != a) a = par[a];
        if (id[a] < 0) { id[a] = nb; btype[nb] = -1; nb++; }
        comp[s] = id[a];
        if (ty[s] == 9) { fprintf(stderr, "same-type fact violated\n"); exit(1); }
        if (ty[s] >= 0) {
            if (btype[comp[s]] >= 0 && btype[comp[s]] != ty[s]) { fprintf(stderr, "mixed bundle\n"); exit(1); }
            btype[comp[s]] = ty[s];
        }
    }
    return nb;
}
/* collapse each bundle to one chord; output leximin collapsed word D (length 2*nb),
   sizes sz[] and types ty[] indexed by chord of D */
static int collapse(const int *w, int L, int *D, int *sz, int *ty) {
    int comp[32], bt[32];
    int nb = bundles(w, L, comp, bt);
    int seen[32], lab[32], cnt[32], LD = 0, nx = 0;
    memset(seen, 0, sizeof seen); memset(cnt, 0, sizeof cnt);
    for (int b = 0; b < nb; b++) lab[b] = -1;
    int symseen[32]; memset(symseen, 0, sizeof symseen);
    for (int s = 0; s < L / 2; s++) cnt[comp[s]]++;
    /* walk the word; emit bundle label at the first chord of each block */
    int lastb = -1, lastside = -1;
    for (int i = 0; i < L; i++) {
        int s = w[i], b = comp[s], side = symseen[s]++;
        if (b == lastb && side == lastside) continue;   /* same block continues */
        lastb = b; lastside = side;
        if (lab[b] < 0) { lab[b] = nx; sz[nx] = cnt[b]; ty[nx] = bt[b]; nx++; }
        D[LD++] = lab[b];
    }
    (void)seen;
    if (LD != 2 * nb) { fprintf(stderr, "collapse: blocks not contiguous\n"); exit(1); }
    return nb;
}
/* expansion: D on t chords, sizes sz, types ty (0 cross,1 nest) -> word */
static int expand(const int *D, int t, const int *sz, const int *ty, int *w) {
    int base[32], seen[32], L = 0, nx = 0;
    memset(seen, 0, sizeof seen);
    for (int c = 0; c < t; c++) { base[c] = nx; nx += sz[c]; }
    for (int i = 0; i < 2 * t; i++) {
        int c = D[i];
        if (!seen[c] || ty[c] == 0) for (int q = 0; q < sz[c]; q++) w[L++] = base[c] + q;
        else for (int q = sz[c] - 1; q >= 0; q--) w[L++] = base[c] + q;
        seen[c] = 1;
    }
    return L;
}
static void canon(int *w, int L) {
    int mp[64]; for (int i = 0; i < 64; i++) mp[i] = -1;
    int nx = 0;
    for (int i = 0; i < L; i++) { if (mp[w[i]] < 0) mp[w[i]] = nx++; w[i] = mp[w[i]]; }
}

/* ---------- enumeration of leximin DOWs ---------- */
typedef void (*wordcb)(const int *w, int L, void *ctx);
static void enum_rec(int *w, int pos, int L, int nx, int n, int *open, wordcb cb, void *ctx) {
    if (pos == L) { cb(w, L, ctx); return; }
    if (nx < n && (L - pos) > 0) {           /* open a new symbol */
        int rem_open = 0; for (int s = 0; s < nx; s++) rem_open += open[s];
        if (rem_open + 1 <= L - pos - 1) {
            w[pos] = nx; open[nx] = 1;
            enum_rec(w, pos + 1, L, nx + 1, n, open, cb, ctx);
            open[nx] = 0;
        }
    }
    for (int s = 0; s < nx; s++) if (open[s]) {   /* close an open symbol */
        w[pos] = s; open[s] = 0;
        enum_rec(w, pos + 1, L, nx, n, open, cb, ctx);
        open[s] = 1;
    }
}
static void enum_dows(int n, wordcb cb, void *ctx) {
    int w[MAXL], open[32] = {0};
    enum_rec(w, 0, 2 * n, 0, n, open, cb, ctx);
}

/* ---------- Part A ---------- */
typedef struct { long long cnt[6]; long long total; } countA;
static void cbA(const int *w, int L, void *ctx) {
    countA *c = ctx;
    c->cnt[pi_class(w, L, 3)]++;
    c->total++;
}

/* ---------- Part B: exact sets of canonical keys ---------- */
typedef struct { u128 *k; unsigned char *o; size_t cap, cnt; } Set;
static void sinit(Set *s, size_t cap) { s->cap = cap; s->cnt = 0; s->k = malloc(cap * sizeof(u128)); s->o = calloc(cap, 1); }
static void sfree(Set *s) { free(s->k); free(s->o); }
static uint64_t hh(u128 x) {
    uint64_t a = (uint64_t)x ^ ((uint64_t)(x >> 64) * 0x9E3779B97F4A7C15ULL);
    a ^= a >> 31; a *= 0xD6E8FEB86659FD93ULL; a ^= a >> 32; a *= 0xD6E8FEB86659FD93ULL; a ^= a >> 32;
    return a;
}
static int sadd(Set *s, u128 x) {
    if (2 * (s->cnt + 1) > s->cap) {
        Set t; sinit(&t, 2 * s->cap);
        for (size_t i = 0; i < s->cap; i++) if (s->o[i]) sadd(&t, s->k[i]);
        sfree(s); *s = t;
    }
    size_t i = hh(x) & (s->cap - 1);
    while (s->o[i]) { if (s->k[i] == x) return 0; i = (i + 1) & (s->cap - 1); }
    s->o[i] = 1; s->k[i] = x; s->cnt++; return 1;
}
static u128 key_of(const int *w, int L) {   /* w leximin, labels < 16, L <= 32 */
    u128 k = 0;
    for (int i = 0; i < L; i++) k = (k << 4) | (u128)w[i];
    return k;
}
static void unkey(u128 k, int L, int *w) { for (int i = L - 1; i >= 0; i--) { w[i] = (int)(k & 15); k >>= 4; } }
typedef struct { int cnt; int *data; } WL;   /* list of words of fixed size */
/* build level-k lists from level k-1 lists for size n; if keep, store words */
static long long build_level(WL *prev, int n, WL *out, int keep) {
    Set s; sinit(&s, 1 << 12);
    int w[MAXL];
    for (int m = 1; m <= n; m++) {
        int sz = n - m, Lu = 2 * sz;
        for (int idx = 0; idx < prev[sz].cnt; idx++) {
            const int *u = prev[sz].data + (size_t)idx * Lu;
            for (int typ = 0; typ < (m == 1 ? 1 : 2); typ++)
                for (int i = 0; i <= Lu; i++) for (int j = i; j <= Lu; j++) {
                    int L = 0;
                    for (int a = 0; a < i; a++) w[L++] = u[a];
                    for (int q = 0; q < m; q++) w[L++] = 40 + q;
                    for (int a = i; a < j; a++) w[L++] = u[a];
                    for (int q = 0; q < m; q++) w[L++] = 40 + (typ == 0 ? q : m - 1 - q);
                    for (int a = j; a < Lu; a++) w[L++] = u[a];
                    canon(w, L);
                    sadd(&s, key_of(w, L));
                }
        }
    }
    long long c = (long long)s.cnt;
    if (keep) {
        out->cnt = (int)s.cnt; out->data = malloc(sizeof(int) * (size_t)(2 * n) * (s.cnt + 1));
        size_t q = 0;
        for (size_t i = 0; i < s.cap; i++) if (s.o[i]) { unkey(s.k[i], 2 * n, out->data + q * 2 * n); q++; }
    }
    sfree(&s);
    return c;
}

/* ---------- formulas (exact integer arithmetic) ---------- */
static long long a2(long long n) { return (7 * n * n * n - 18 * n * n - 7 * n + 30) / 3; }
static long long a3(long long n) {
    return (n - 3) * (121 * n * n * n * n * n - 756 * n * n * n * n + 667 * n * n * n + 1196 * n * n + 8092 * n - 18680) / 120;
}
static long long binom(long long a, long long b) {
    if (b < 0 || a < b) return 0;
    long long r = 1;
    for (long long i = 1; i <= b; i++) r = r * (a - b + i) / i;
    return r;
}

/* ---------- Part C ---------- */
typedef struct { int nD; int D[24][8]; } dlist_t;
static int gD[200][8], gnD;
static void cbD(const int *w, int L, void *ctx) { (void)ctx; memcpy(gD[gnD++], w, sizeof(int) * L); }

/* ---------- random ---------- */
static uint64_t rs = 0x123456789ABCDEFULL;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static int rndint(int m) { return (int)(rnd() % (uint64_t)m); }
static int random_dow(int n, int *w) {      /* uniform random matching, then canon */
    int L = 2 * n;
    for (int i = 0; i < L; i++) w[i] = i / 2;
    for (int i = L - 1; i > 0; i--) { int j = rndint(i + 1); int t = w[i]; w[i] = w[j]; w[j] = t; }
    canon(w, L);
    return L;
}
/* insert a tau-twin of chord c: new symbol 'ns' placed immediately after (side=1) or
   before (side=0) c at its left endpoint, and on the matching side at the right endpoint */
static int add_twin(const int *w, int L, int c, int tau, int side, int ns, int *out) {
    int seen = 0, L2 = 0;
    for (int i = 0; i < L; i++) {
        int before, after;
        if (w[i] == c) {
            int left = (seen == 0); seen++;
            int sd = left ? side : (tau == 0 ? side : 1 - side);
            before = (sd == 0); after = (sd == 1);
            if (before) out[L2++] = ns;
            out[L2++] = c;
            if (after) out[L2++] = ns;
        } else out[L2++] = w[i];
    }
    return L2;
}

int main(int argc, char **argv) {
    int NA = argc > 1 ? atoi(argv[1]) : 8;
    int NB = argc > 2 ? atoi(argv[2]) : 14;
    int TR = argc > 3 ? atoi(argv[3]) : 20000;
    long long A2[40] = {0}, A3[40] = {0}, B2[40] = {0}, B3[40] = {0}, B1[40] = {0};

    printf("== Part A: exhaustive classification of all leximin DOWs (PI from the definition)\n");
    printf(" n   (2n-1)!!     PI=1   PI=2      PI=3        PI>=4\n");
    for (int n = 1; n <= NA; n++) {
        countA c; memset(&c, 0, sizeof c);
        enum_dows(n, cbA, &c);
        A2[n] = c.cnt[2]; A3[n] = c.cnt[3];
        printf("%2d %11lld %6lld %6lld %9lld %12lld\n", n, c.total, c.cnt[1], c.cnt[2], c.cnt[3], c.cnt[4]);
        fflush(stdout);
    }

    printf("\n== Part B: exact sets of PI<=k leximin words built by inverting reductions\n");
    {
        WL L1[40], L2[40], L0[40];
        for (int n = 0; n <= NB; n++) { L0[n].cnt = 0; L0[n].data = NULL; }
        L0[0].cnt = 1; L0[0].data = malloc(sizeof(int));
        L1[0] = L0[0]; L2[0] = L0[0];
        for (int n = 1; n <= NB; n++) build_level(L0, n, &L1[n], 1);
        for (int n = 1; n <= NB; n++) build_level(L1, n, &L2[n], 1);
        printf(" n  #PI<=1  #PI<=2   #PI<=3     PI=2    PI=3\n");
        for (int n = 1; n <= NB; n++) {
            long long c3 = build_level(L2, n, NULL, 0);
            B1[n] = L1[n].cnt; B2[n] = L2[n].cnt - L1[n].cnt; B3[n] = c3 - L2[n].cnt;
            printf("%2d %7d %7d %9lld %8lld %8lld\n", n, L1[n].cnt, L2[n].cnt, c3, B2[n], B3[n]);
            fflush(stdout);
        }
    }

    printf("\n== Part C: pattern sum over collapsed diagrams with t<=4 chords\n");
    {
        long long Nob[6][6]; memset(Nob, 0, sizeof Nob);
        long long fpat[64]; memset(fpat, 0, sizeof fpat);
        int npat_valid = 0, npat_valid_pi2 = 0, disagreements = 0, npat_total = 0;
        for (int t = 1; t <= 4; t++) {
            gnD = 0; enum_dows(t, cbD, NULL);
            for (int d = 0; d < gnD; d++)
                for (int sig = 0; sig < (1 << t); sig++) {
                    int bigs[8], b = 0;
                    for (int c = 0; c < t; c++) if (sig >> c & 1) bigs[b++] = c;
                    for (int tau = 0; tau < (1 << b); tau++) {
                        int res[2][2];   /* [size 2 or 3][valid, pi<=2] */
                        int sz[8], ty[8], w[MAXL];
                        for (int big = 2; big <= 3; big++) {
                            for (int c = 0; c < t; c++) { sz[c] = 1; ty[c] = 0; }
                            for (int q = 0; q < b; q++) { sz[bigs[q]] = big; ty[bigs[q]] = tau >> q & 1; }
                            int L = expand(gD[d], t, sz, ty, w);
                            int D2[16], s2[16], t2[16];
                            int nb = collapse(w, L, D2, s2, t2);
                            int valid = (nb == t) && !memcmp(D2, gD[d], sizeof(int) * 2 * t);
                            for (int c = 0; valid && c < t; c++)
                                if (s2[c] != sz[c] || (sz[c] >= 2 && t2[c] != ty[c])) valid = 0;
                            res[big - 2][0] = valid;
                            res[big - 2][1] = pi_le(w, L, 2);
                        }
                        npat_total++;
                        if (res[0][0] != res[1][0] || (res[0][0] && res[0][1] != res[1][1])) disagreements++;
                        if (!res[0][0]) continue;
                        npat_valid++;
                        if (!res[0][1]) continue;
                        npat_valid_pi2++;
                        int o = t - b;
                        Nob[o][b]++;
                        for (int n = 1; n < 64; n++) {
                            long long cnt;
                            if (b == 0) cnt = (n == t);
                            else cnt = (n - o - 2 * b >= 0) ? binom(n - o - b - 1, b - 1) : 0;
                            fpat[n] += cnt;
                        }
                    }
                }
        }
        printf(" patterns examined %d, valid %d, valid with PI<=2: %d\n", npat_total, npat_valid, npat_valid_pi2);
        printf(" size-2 vs size-3 expansions disagree (validity or PI<=2): %d\n", disagreements);
        printf(" N[o][b] = number of valid PI<=2 patterns with o singletons and b big bundles:\n");
        for (int o = 0; o <= 4; o++) for (int b = 0; o + b <= 4; b++)
            if (Nob[o][b]) printf("   o=%d b=%d : %lld\n", o, b, Nob[o][b]);
        int bad = 0;
        printf(" n  pattern-sum f(n)  f(n)-2   formula a(n)\n");
        for (int n = 3; n < 64; n++) {
            if (fpat[n] - 2 != a2(n)) bad++;
            if (n <= 12) printf("%2d %10lld %10lld %10lld\n", n, fpat[n], fpat[n] - 2, a2(n));
        }
        printf(" pattern sum minus 2 equals (7n^3-18n^2-7n+30)/3 for all 3<=n<=63: %s\n", bad ? "NO" : "yes");
        for (int n = 1; n <= NA; n++) if (fpat[n] - 2 != A2[n] && n >= 2) printf(" MISMATCH with Part A at n=%d\n", n);
        for (int n = 1; n <= NB; n++) if (fpat[n] - 2 != B2[n] && n >= 2) printf(" MISMATCH with Part B at n=%d\n", n);
    }

    printf("\n== Part D: random tests of the stability lemma (exact PI by subset DP)\n");
    {
        int fa = 0, fb = 0, fdel = 0, done = 0;
        int dist[16] = {0};
        for (int tr = 0; tr < TR; tr++) {
            int n0 = 2 + rndint(7);                     /* base size 2..8 */
            int u[MAXL], w[MAXL], wp[MAXL];
            int L = random_dow(n0, u);
            /* create a bundle of size >= 2: add a random-type twin to a random chord */
            int c = rndint(n0), tau = rndint(2);
            L = add_twin(u, L, c, tau, rndint(2), n0, w);
            canon(w, L);
            int n = L / 2;
            int comp[32], bt[32];
            int nb = bundles(w, L, comp, bt);
            /* choose a random maximal bundle of size >= 2 */
            int cand[32], nc = 0, bsz[32] = {0};
            for (int s = 0; s < n; s++) bsz[comp[s]]++;
            for (int bb = 0; bb < nb; bb++) if (bsz[bb] >= 2) cand[nc++] = bb;
            if (!nc) continue;
            int P = cand[rndint(nc)];
            int members[32], nm = 0;
            for (int s = 0; s < n; s++) if (comp[s] == P) members[nm++] = s;
            int p = members[rndint(nm)];
            int L2 = add_twin(w, L, p, bt[P], rndint(2), n, wp);
            /* (a) collapse of wp equals collapse of w with P one larger */
            int D1[64], s1[32], t1[32], D2[64], s2[32], t2[32];
            int nb1 = collapse(w, L, D1, s1, t1);
            int wc[MAXL]; memcpy(wc, wp, sizeof(int) * L2); canon(wc, L2);
            int nb2 = collapse(wc, L2, D2, s2, t2);
            int ok = (nb1 == nb2) && !memcmp(D1, D2, sizeof(int) * 2 * nb1);
            int diff = 0;
            for (int q = 0; ok && q < nb1; q++) {
                if (t1[q] != t2[q]) ok = 0;
                diff += s2[q] - s1[q];
                if (s2[q] != s1[q] && s2[q] != s1[q] + 1) ok = 0;
            }
            if (!ok || diff != 1) fa++;
            /* (b) PI unchanged */
            int pw = pi_exact(w, L), pwp = pi_exact(wc, L2);
            if (pw != pwp) fb++;
            if (pw < 16) dist[pw]++;
            /* deleting a random chord never increases PI */
            int x = rndint(n), wd[MAXL], Ld = 0;
            for (int i = 0; i < L; i++) if (w[i] != x) wd[Ld++] = w[i];
            canon(wd, Ld);
            if (pi_exact(wd, Ld) > pw) fdel++;
            done++;
        }
        printf(" trials %d: (a) failures %d, (b) failures %d, deletion-monotonicity failures %d\n", done, fa, fb, fdel);
        printf(" PI distribution of tested w:");
        for (int k = 0; k < 16; k++) if (dist[k]) printf(" PI=%d:%d", k, dist[k]);
        printf("\n");
    }

    printf("\n== Part E: formulas\n");
    printf(" k=2: a(n) = (7n^3-18n^2-7n+30)/3\n");
    for (int n = 3; n <= (NA > NB ? NA : NB); n++) {
        long long obsA = n <= NA ? A2[n] : -1, obsB = n <= NB ? B2[n] : -1;
        printf("  n=%2d formula %8lld  exhaustive %8lld  generated %8lld  %s\n", n, a2(n), obsA, obsB,
               ((obsA < 0 || obsA == a2(n)) && (obsB < 0 || obsB == a2(n))) ? "ok" : "MISMATCH");
    }
    printf(" k=3: a(n,3) = (n-3)(121n^5-756n^4+667n^3+1196n^2+8092n-18680)/120\n");
    for (int n = 3; n <= (NA > NB ? NA : NB); n++) {
        long long obsA = n <= NA ? A3[n] : -1, obsB = n <= NB ? B3[n] : -1;
        printf("  n=%2d formula %10lld  exhaustive %10lld  generated %10lld  %s\n", n, a3(n), obsA, obsB,
               ((obsA < 0 || obsA == a3(n)) && (obsB < 0 || obsB == a3(n))) ? "ok" : "MISMATCH");
    }
    return 0;
}
