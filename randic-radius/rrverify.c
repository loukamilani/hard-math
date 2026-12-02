/*
 * rrverify.c -- independent computer checks for the note
 *   "Randic index versus radius: maximum degree 6, subcubic blocks, at most n+5 edges".
 *
 * Build:   gcc -O2 -o rrverify rrverify.c -lm
 * Needs nauty's geng and labelg on the PATH, called nauty-geng / nauty-labelg
 * (Debian/Ubuntu names).  Set GENG=geng LABELG=labelg in the environment otherwise.
 *
 * Modes
 *   rrverify graphs N [extra geng options]   all connected graphs on N vertices
 *   rrverify bags C                          all bags whose core has C vertices
 *   rrverify local                           discharging bounds over local configurations
 *   rrverify sharp                           the Z-W-X family (bag inequality R' >= c/2 fails at max degree 6)
 *   rrverify random SEED COUNT KIND          random graphs, critical reduction, extracted bags (KIND 0..8)
 *   rrverify all [full]                      everything above, in the order of the published output;
 *                                            "full" adds all 11,716,571 connected graphs on 10 vertices
 *
 * Every mode ends with a line "failed checks: K".  K must be 0.
 * R' (the sum of 1/max(d_u,d_v)) and every discharging quantity is computed in exact rational
 * arithmetic; only the Randic index R itself is computed in long double (tolerance 1e-9).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

typedef long long ll;
typedef __int128 i128;

static ll FAILS = 0;
#define FAIL(...) do { FAILS++; if (FAILS <= 50) { printf("FAIL: "); printf(__VA_ARGS__); printf("\n"); } } while (0)

/* ------------------------------------------------------------------ rationals */
typedef struct { i128 n, d; } Q;
static i128 iabs128(i128 a) { return a < 0 ? -a : a; }
static i128 igcd(i128 a, i128 b) { a = iabs128(a); b = iabs128(b); while (b) { i128 t = a % b; a = b; b = t; } return a; }
static Q Qm(i128 n, i128 d) { Q r; if (d < 0) { n = -n; d = -d; } i128 g = igcd(n, d); if (g > 1) { n /= g; d /= g; } if (n == 0) d = 1; r.n = n; r.d = d; return r; }
static Q Qf(ll n, ll d) { return Qm(n, d); }
static Q Qadd(Q a, Q b) { return Qm(a.n * b.d + b.n * a.d, a.d * b.d); }
static Q Qsub(Q a, Q b) { return Qm(a.n * b.d - b.n * a.d, a.d * b.d); }
static Q Qmuli(Q a, ll k) { return Qm(a.n * k, a.d); }
static Q Qdivi(Q a, ll k) { return Qm(a.n, a.d * k); }
static int Qcmp(Q a, Q b) { i128 l = a.n * b.d, r = b.n * a.d; return l < r ? -1 : (l > r ? 1 : 0); }
static int Qsgn(Q a) { return a.n < 0 ? -1 : (a.n > 0); }
static Q Qmax(Q a, Q b) { return Qcmp(a, b) >= 0 ? a : b; }
static Q Qmin(Q a, Q b) { return Qcmp(a, b) <= 0 ? a : b; }
static char QSB[16][64]; static int QSI = 0;
static const char *Qs(Q a) { char *b = QSB[QSI++ & 15]; if (a.d == 1) sprintf(b, "%lld", (ll)a.n); else sprintf(b, "%lld/%lld", (ll)a.n, (ll)a.d); return b; }

/* ------------------------------------------------------------------ graphs */
#define MAXD 256
#define MAXV 40000
typedef struct { int n; int *deg; int *adj; } Graph;
#define A(g, u, i) ((g)->adj[(size_t)(u) * MAXD + (i)])
static Graph *gnew(int n) { Graph *g = malloc(sizeof(Graph)); g->n = n; g->deg = calloc(n > 0 ? n : 1, sizeof(int)); g->adj = malloc((size_t)(n > 0 ? n : 1) * MAXD * sizeof(int)); return g; }
static void gfree(Graph *g) { if (!g) return; free(g->deg); free(g->adj); free(g); }
static Graph *gcopy(const Graph *g) { Graph *h = gnew(g->n); memcpy(h->deg, g->deg, g->n * sizeof(int)); memcpy(h->adj, g->adj, (size_t)g->n * MAXD * sizeof(int)); return h; }
static int hasedge(const Graph *g, int u, int v) { for (int i = 0; i < g->deg[u]; i++) if (A(g, u, i) == v) return 1; return 0; }
static void addedge(Graph *g, int u, int v) {
    if (u == v || hasedge(g, u, v)) { fprintf(stderr, "bad edge %d %d\n", u, v); exit(2); }
    if (g->deg[u] >= MAXD || g->deg[v] >= MAXD) { fprintf(stderr, "MAXD exceeded\n"); exit(2); }
    A(g, u, g->deg[u]++) = v; A(g, v, g->deg[v]++) = u;
}
static void deledge(Graph *g, int u, int v) {
    for (int i = 0; i < g->deg[u]; i++) if (A(g, u, i) == v) { A(g, u, i) = A(g, u, --g->deg[u]); break; }
    for (int i = 0; i < g->deg[v]; i++) if (A(g, v, i) == u) { A(g, v, i) = A(g, v, --g->deg[v]); break; }
}
static int nedges(const Graph *g) { int s = 0; for (int i = 0; i < g->n; i++) s += g->deg[i]; return s / 2; }
static int maxdeg(const Graph *g) { int D = 0; for (int i = 0; i < g->n; i++) if (g->deg[i] > D) D = g->deg[i]; return D; }

/* induced subgraph on vertices with keep[v] != 0; newid[v] receives the new label (or -1) */
static Graph *induced(const Graph *g, const char *keep, int *newid) {
    int c = 0;
    for (int v = 0; v < g->n; v++) newid[v] = keep[v] ? c++ : -1;
    Graph *h = gnew(c);
    for (int u = 0; u < g->n; u++) if (keep[u])
        for (int i = 0; i < g->deg[u]; i++) { int w = A(g, u, i); if (keep[w] && u < w) addedge(h, newid[u], newid[w]); }
    return h;
}

static int QU[MAXV], DIST[MAXV];
/* BFS; returns eccentricity of s, or -1 if the graph is disconnected */
static int bfs(const Graph *g, int s, int *dist) {
    for (int i = 0; i < g->n; i++) dist[i] = -1;
    int h = 0, t = 0, mx = 0; QU[t++] = s; dist[s] = 0;
    while (h < t) { int u = QU[h++]; for (int i = 0; i < g->deg[u]; i++) { int w = A(g, u, i); if (dist[w] < 0) { dist[w] = dist[u] + 1; if (dist[w] > mx) mx = dist[w]; QU[t++] = w; } } }
    return t == g->n ? mx : -1;
}
static int connected(const Graph *g) { return g->n == 0 || bfs(g, 0, DIST) >= 0; }
static void raddiam(const Graph *g, int *rad, int *diam) {
    int r = 1 << 30, D = 0;
    for (int s = 0; s < g->n; s++) { int e = bfs(g, s, DIST); if (e < 0) { *rad = *diam = -1; return; } if (e < r) r = e; if (e > D) D = e; }
    *rad = r; *diam = D;
}
static Q RprimeQ(const Graph *g) {
    static ll cnt[MAXD + 2]; int D = maxdeg(g);
    for (int k = 0; k <= D; k++) cnt[k] = 0;
    for (int u = 0; u < g->n; u++) for (int i = 0; i < g->deg[u]; i++) { int w = A(g, u, i); if (u < w) { int k = g->deg[u] > g->deg[w] ? g->deg[u] : g->deg[w]; cnt[k]++; } }
    Q s = Qf(0, 1); for (int k = 1; k <= D; k++) if (cnt[k]) s = Qadd(s, Qf(cnt[k], k));
    return s;
}
static long double randic(const Graph *g) {
    long double s = 0;
    for (int u = 0; u < g->n; u++) for (int i = 0; i < g->deg[u]; i++) { int w = A(g, u, i); if (u < w) s += 1.0L / sqrtl((long double)g->deg[u] * g->deg[w]); }
    return s;
}
/* components of G - v: comp[u] = label, comp[v] = -1; returns the number of components */
static int comps_minus(const Graph *g, int v, int *comp) {
    for (int i = 0; i < g->n; i++) comp[i] = -1;
    int c = 0;
    for (int s = 0; s < g->n; s++) {
        if (s == v || comp[s] >= 0) continue;
        int h = 0, t = 0; QU[t++] = s; comp[s] = c;
        while (h < t) { int u = QU[h++]; for (int i = 0; i < g->deg[u]; i++) { int w = A(g, u, i); if (w != v && comp[w] < 0) { comp[w] = c; QU[t++] = w; } } }
        c++;
    }
    return c;
}
/* s(v): sum of the two largest block degrees at v (blocks at v <-> components of G - v) */
static int sval(const Graph *g, int v, int *comp, int *ncomp) {
    int c = comps_minus(g, v, comp); *ncomp = c;
    if (c <= 1) return g->deg[v];
    int cnt[MAXD + 1]; for (int i = 0; i < c && i <= MAXD; i++) cnt[i] = 0;
    for (int i = 0; i < g->deg[v]; i++) cnt[comp[A(g, v, i)]]++;
    int a = 0, b = 0;
    for (int i = 0; i < c; i++) { if (cnt[i] > a) { b = a; a = cnt[i]; } else if (cnt[i] > b) b = cnt[i]; }
    return a + b;
}
static void g6enc(const Graph *g, char *out) { /* out must hold 400 bytes */
    if (g->n > 62) { sprintf(out, "(graph on %d vertices)", g->n); return; }
    int n = g->n, k = 0, bit = 0, x = 0; out[k++] = 63 + n;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) { x = (x << 1) | hasedge(g, i, j); if (++bit == 6) { out[k++] = 63 + x; x = 0; bit = 0; } }
    if (bit) { x <<= (6 - bit); out[k++] = 63 + x; }
    out[k] = 0;
}
static Graph *g6dec(const char *s) {
    int n = s[0] - 63; Graph *g = gnew(n); int k = 1, bit = 0, x = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
        if (bit == 0) { x = s[k++] - 63; bit = 6; }
        bit--; if ((x >> bit) & 1) addedge(g, i, j);
    }
    return g;
}

/* ------------------------------------------------------------------ bridges, cut vertices (Tarjan) */
static int TIN[MAXV], LOW[MAXV], NCOMP[MAXV], TMR;
static char *ISBR; /* ISBR[u*MAXD+i] = 1 if edge (u, A(u,i)) is a bridge */
static void tarjan_rec(const Graph *g, int u, int p) {
    TIN[u] = LOW[u] = TMR++; int children = 0, art = 0;
    for (int i = 0; i < g->deg[u]; i++) {
        int w = A(g, u, i); if (w == p) continue;
        if (TIN[w] >= 0) { if (TIN[w] < LOW[u]) LOW[u] = TIN[w]; }
        else {
            tarjan_rec(g, w, u); if (LOW[w] < LOW[u]) LOW[u] = LOW[w]; children++;
            if (LOW[w] > TIN[u]) { ISBR[(size_t)u * MAXD + i] = 1; for (int j = 0; j < g->deg[w]; j++) if (A(g, w, j) == u) ISBR[(size_t)w * MAXD + j] = 1; }
            if (LOW[w] >= TIN[u]) art++;
        }
    }
    NCOMP[u] = (p < 0) ? children : 1 + art;
}
static int tarjan(const Graph *g) { /* g connected; returns number of bridges */
    if (!ISBR) ISBR = malloc((size_t)MAXV * MAXD);
    memset(ISBR, 0, (size_t)g->n * MAXD);
    for (int i = 0; i < g->n; i++) TIN[i] = -1;
    TMR = 0; if (g->n) tarjan_rec(g, 0, -1);
    int nb = 0; for (int u = 0; u < g->n; u++) for (int i = 0; i < g->deg[u]; i++) if (ISBR[(size_t)u * MAXD + i] && u < A(g, u, i)) nb++;
    return nb;
}
static int bridgeless_conn(const Graph *g) { if (!connected(g)) return 0; return tarjan(g) == 0; }

/* change of R' when the edge vw is deleted, computed from the weights of the edges at v and w */
static Q delta_delete(const Graph *g, int v, int w) {
    int dv = g->deg[v], dw = g->deg[w];
    Q ch = Qf(-1, dv > dw ? dv : dw);
    for (int t = 0; t < 2; t++) {
        int a = t ? w : v, b = t ? v : w, da = g->deg[a];
        for (int i = 0; i < da; i++) {
            int x = A(g, a, i); if (x == b) continue;
            int dx = g->deg[x];
            int m0 = da > dx ? da : dx, m1 = (da - 1) > dx ? (da - 1) : dx;
            if (m0 != m1) ch = Qadd(ch, Qsub(Qf(1, m1), Qf(1, m0)));
        }
    }
    return ch;
}

/* ------------------------------------------------------------------ bags */
static int isbag(const Graph *H, char *why) {
    int n = H->n; strcpy(why, "ok");
    if (!connected(H)) { strcpy(why, "disconnected"); return 0; }
    char keep[MAXV]; int nid[MAXV], c = 0;
    for (int v = 0; v < n; v++) { keep[v] = H->deg[v] >= 2; c += keep[v]; }
    if (c < 3) { strcpy(why, "core<3"); return 0; }
    for (int v = 0; v < n; v++) { int p = 0; for (int i = 0; i < H->deg[v]; i++) p += H->deg[A(H, v, i)] == 1; if (p > 1) { strcpy(why, "two pendants"); return 0; } }
    Graph *C = induced(H, keep, nid);
    int ok = bridgeless_conn(C); gfree(C);
    if (!ok) { strcpy(why, "core not bridgeless+connected"); return 0; }
    Q R0 = RprimeQ(H);
    for (int u = 0; u < n; u++) if (keep[u]) for (int i = 0; i < H->deg[u]; i++) {
        int w = A(H, u, i); if (!keep[w] || w < u) continue;
        Graph *H2 = gcopy(H); deledge(H2, u, w); Q R1 = RprimeQ(H2); gfree(H2);
        if (Qcmp(R1, R0) <= 0) { strcpy(why, "core edge not critical"); return 0; }
    }
    return 1;
}

typedef struct {
    ll nbags, byD[20];
    Q min_rad_slack; int have_min; ll eq_rad; char eqex[8][480]; int neqex; int eq_maxc, eq_minc;
    Q min_half_slack[20]; int have_half[20];
    Q maxdem[12]; Q minfinal[12]; int have_final[12];
    ll t2i, t2ii, t2ii_bad, t2iii, n_star_ok;
    int maxNbad, maxcore, maxradC;
    Q min_sg_nbad6; int have_sg6;
    ll nbelow6; char below6[6][480]; int nb6ex;
} BagStats;
static void bs_init(BagStats *b) { memset(b, 0, sizeof(*b)); for (int i = 0; i < 12; i++) b->maxdem[i] = Qf(0, 1); }

static int CMPD_deg[MAXV];
static int cmpd(const void *a, const void *b) { int x = *(const int *)a, y = *(const int *)b; if (CMPD_deg[x] != CMPD_deg[y]) return CMPD_deg[x] - CMPD_deg[y]; return x - y; }

/* full analysis of one bag H: identities, criticality formula, discharging bounds, Theorem 2 */
static void analyse_bag(const Graph *H, BagStats *bs, const char *label) {
    int n = H->n; char why[64];
    if (!isbag(H, why)) { FAIL("[%s] not a bag (%s)", label, why); return; }
    bs->nbags++;
    static int d[MAXV], core[MAXV], p[MAXV], lo[MAXV], eq[MAXV], hi[MAXV], degC[MAXV], nid[MAXV], ord[MAXV];
    static char keep[MAXV]; static Q g_[MAXV], pre[MAXV], del[MAXV], fin[MAXV];
    int c = 0, D = maxdeg(H);
    for (int v = 0; v < n; v++) { d[v] = H->deg[v]; core[v] = d[v] >= 2; keep[v] = core[v]; c += core[v]; }
    Graph *C = induced(H, keep, nid);
    int radC, diamC; raddiam(C, &radC, &diamC);
    int DC = maxdeg(C);
    for (int v = 0; v < n; v++) if (core[v]) degC[v] = C->deg[nid[v]];
    Q Rp = RprimeQ(H);
    if (D < 20) bs->byD[D]++;
    if (c > bs->maxcore) bs->maxcore = c;
    if (radC > bs->maxradC) bs->maxradC = radC;
    /* local quantities */
    Q sg = Qf(0, 1);
    for (int v = 0; v < n; v++) if (core[v]) {
        p[v] = lo[v] = eq[v] = hi[v] = 0;
        for (int i = 0; i < d[v]; i++) { int w = A(H, v, i); if (d[w] == 1) p[v]++; if (d[w] < d[v]) lo[v]++; else if (d[w] == d[v]) eq[v]++; else hi[v]++; }
        if (lo[v] < 1 || d[v] < 3) FAIL("[%s] (B2) fails at a vertex of degree %d", label, d[v]);
        if (d[v] == 3 && !(p[v] == 1 && lo[v] == 1 && hi[v] == 2)) FAIL("[%s] (L3) fails", label);
        {   int j3 = 0, def4 = 0;
            for (int i = 0; i < d[v]; i++) { int w = A(H, v, i); j3 += d[w] == 3; }
            /* (L3'): a vertex with a 3-neighbour has l > d - d(d-1)/6 */
            if (j3 && 6 * lo[v] <= 6 * d[v] - d[v] * (d[v] - 1)) FAIL("[%s] (L3')", label);
            /* (L4) */
            if (d[v] == 4) { int ok = (j3 == 0) ? (lo[v] == 1 && p[v] == 1) : ((j3 == 2 && p[v] == 1) || (j3 == 3) || (j3 == 4 && p[v] == 0)); if (!ok) FAIL("[%s] (L4)", label); }
            /* (L4'): a 5-vertex with a 4-neighbour u having l_u = 1 has l >= 4 (lo[] of u computed below, so recount) */
            if (d[v] == 5) for (int i = 0; i < d[v]; i++) { int u = A(H, v, i); if (d[u] != 4) continue; int lu = 0; for (int j = 0; j < 4; j++) lu += d[A(H, u, j)] < 4; if (lu == 1) def4 = 1; }
            if (def4 && lo[v] < 4) FAIL("[%s] (L4')", label);
        }
        g_[v] = Qf(lo[v] - hi[v], d[v]);
        sg = Qadd(sg, g_[v]);
    }
    /* (B0) */
    Q b0 = Qadd(Qf(c, 2), Qdivi(sg, 2));
    if (Qcmp(b0, Rp) != 0) FAIL("[%s] (B0) identity fails", label);
    /* (B1): formula versus full recomputation, for every core edge */
    for (int v = 0; v < n; v++) if (core[v]) for (int i = 0; i < d[v]; i++) {
        int w = A(H, v, i); if (!core[w] || w < v) continue;
        Graph *H2 = gcopy(H); deledge(H2, v, w); Q direct = Qsub(RprimeQ(H2), Rp); gfree(H2);
        int a = v, b = w; if (d[a] > d[b]) { a = w; b = v; }
        Q f;
        Q psia = Qf(lo[a], (ll)d[a] * (d[a] - 1)), psib = Qf(lo[b], (ll)d[b] * (d[b] - 1));
        if (d[a] < d[b]) f = Qsub(Qadd(psia, psib), Qf(1, d[b] - 1));
        else f = Qsub(Qadd(psia, psib), Qf(1, d[a]));
        if (Qcmp(f, direct) != 0) FAIL("[%s] (B1) formula %s != direct %s", label, Qs(f), Qs(direct));
        /* (C1)/(C2) equivalent forms */
        int crit = Qsgn(direct) > 0, cform;
        if (d[a] < d[b]) cform = Qcmp(Qadd(psia, psib), Qf(1, d[b] - 1)) > 0; else cform = (lo[a] + lo[b] >= d[a]);
        if (crit != cform) FAIL("[%s] (C1)/(C2) not equivalent to criticality", label);
    }
    /* discharging, vertices processed by increasing degree */
    int nc = 0; for (int v = 0; v < n; v++) if (core[v]) ord[nc++] = v;
    for (int v = 0; v < n; v++) CMPD_deg[v] = d[v];
    qsort(ord, nc, sizeof(int), cmpd);
    for (int k = 0; k < nc; k++) {
        int u = ord[k]; Q x = g_[u];
        for (int i = 0; i < d[u]; i++) { int w = A(H, u, i); if (core[w] && d[w] < d[u]) x = Qsub(x, del[w]); }
        pre[u] = x;
        if (hi[u] >= 1 && Qsgn(x) < 0) del[u] = Qdivi(Qsub(Qf(0, 1), x), hi[u]); else del[u] = Qf(0, 1);
        fin[u] = (hi[u] >= 1) ? Qadd(x, Qmuli(del[u], hi[u])) : x;
    }
    Q sfin = Qf(0, 1); for (int k = 0; k < nc; k++) sfin = Qadd(sfin, fin[ord[k]]);
    if (Qcmp(sfin, sg) != 0) FAIL("[%s] charge not conserved", label);
    /* bad vertices: degree 5, no pendant, two 3-neighbours, three higher neighbours */
    static int bad[MAXV]; int Nbad = 0, N[12] = {0}, N60 = 0;
    for (int v = 0; v < n; v++) bad[v] = 0;
    for (int v = 0; v < n; v++) if (core[v]) {
        int j3 = 0; for (int i = 0; i < d[v]; i++) j3 += d[A(H, v, i)] == 3;
        bad[v] = (d[v] == 5 && p[v] == 0 && j3 == 2 && hi[v] == 3);
        Nbad += bad[v]; if (d[v] < 12) N[d[v]]++;
        if (d[v] == 6) { int has7 = 0; for (int i = 0; i < d[v]; i++) has7 |= d[A(H, v, i)] >= 7; if (!has7) N60++; }
    }
    if (Nbad > bs->maxNbad) bs->maxNbad = Nbad;
    for (int k = 0; k < nc; k++) {
        int u = ord[k], du = d[u];
        if (du < 12 && Qcmp(del[u], bs->maxdem[du]) > 0) bs->maxdem[du] = del[u];
        if (hi[u] == 0 && du < 12) { if (!bs->have_final[du] || Qcmp(fin[u], bs->minfinal[du]) < 0) { bs->minfinal[du] = fin[u]; bs->have_final[du] = 1; } }
        if (hi[u] >= 1 && Qsgn(fin[u]) < 0) FAIL("[%s] vertex with a higher neighbour ends negative", label);
        switch (du) {
        case 3: if (Qcmp(del[u], Qf(1, 6)) != 0) FAIL("[%s] (D3)", label); break;
        case 4: if (Qcmp(del[u], Qf(1, 6)) > 0 || (Qsgn(del[u]) > 0 && lo[u] != 1)) FAIL("[%s] (D4)", label);
                if (hi[u] == 0 && Qsgn(fin[u]) < 0) FAIL("[%s] (D4) local max", label);
                break;
        case 5: if (Qcmp(del[u], Qf(8, 45)) > 0) FAIL("[%s] (D5) > 8/45", label);
                if (Qcmp(del[u], Qf(1, 6)) > 0 && !bad[u]) FAIL("[%s] (D5) non-bad > 1/6", label);
                if (bad[u] && Qcmp(del[u], Qf(8, 45)) != 0) FAIL("[%s] (D5) bad != 8/45", label);
                if (hi[u] == 0 && Qsgn(fin[u]) < 0) FAIL("[%s] (D5) local max", label);
                break;
        case 6: if (Qcmp(del[u], Qf(2, 9)) > 0) FAIL("[%s] (D6) > 2/9", label);
                if (hi[u] == 0) { int b = 0; for (int i = 0; i < du; i++) b += bad[A(H, u, i)]; if (Qcmp(fin[u], Qf(-b, 90)) < 0) FAIL("[%s] (D6) local max", label); } break;
        case 7: if (Qcmp(del[u], Qf(13, 21)) > 0) FAIL("[%s] (D7) > 13/21", label);
                if (hi[u] == 0 && Qcmp(fin[u], Qf(-5 * lo[u], 63)) < 0) FAIL("[%s] (D7) local max", label);
                break;
        case 8: if (hi[u] == 0) {
                    int a5 = 0, a6 = 0, a7 = 0;
                    for (int i = 0; i < du; i++) { int w = A(H, u, i); a5 += d[w] == 5; a6 += d[w] == 6; a7 += d[w] == 7; }
                    Q bnd = Qsub(Qsub(Qsub(Qf(-lo[u], 24), Qf(19 * a7, 42)), Qf(a6, 18)), Qf(a5, 90));
                    if (Qcmp(fin[u], bnd) < 0) FAIL("[%s] (D8)", label);
                } break;
        }
    }
    if (D <= 5 && Qsgn(sg) < 0) FAIL("[%s] sum g < 0 with max degree <= 5", label);
    if (D <= 6) {
        if (Qcmp(sg, Qf(-Nbad, 30)) < 0) FAIL("[%s] sum g < -Nbad/30", label);
        Q t = Qadd(sg, Qf(Nbad, 30));
        if (!bs->have_sg6 || Qcmp(t, bs->min_sg_nbad6) < 0) { bs->min_sg_nbad6 = t; bs->have_sg6 = 1; }
    }
    if (D <= 7 && Qcmp(sg, Qsub(Qf(-N60, 15), Qf(5 * N[7], 9))) < 0) FAIL("[%s] sum g bound for max degree 7", label);
    /* Theorem 2 */
    Q radp1 = Qf(radC + 1, 1);
    Q half = Qf(c, 2);
    if (D < 20) { Q t = Qsub(Rp, half); if (!bs->have_half[D] || Qcmp(t, bs->min_half_slack[D]) < 0) { bs->min_half_slack[D] = t; bs->have_half[D] = 1; } }
    Q slack = Qsub(Rp, radp1);
    if (!bs->have_min || Qcmp(slack, bs->min_rad_slack) < 0) { bs->min_rad_slack = slack; bs->have_min = 1; }
    if (Qsgn(slack) < 0) FAIL("[%s] bag inequality R'(H) >= rad(C)+1 fails: R'=%s rad=%d", label, Qs(Rp), radC);
    if (Qsgn(slack) == 0) { if (bs->eq_rad == 0 || c > bs->eq_maxc) bs->eq_maxc = c; if (bs->eq_rad == 0 || c < bs->eq_minc) bs->eq_minc = c; }
    if (Qsgn(slack) == 0) { bs->eq_rad++; if (bs->neqex < 8) { char s6[400]; g6enc(H, s6); snprintf(bs->eqex[bs->neqex++], 480, "%s (c=%d, rad(C)=%d)", s6, c, radC); } }
    if (D <= 6 && Qcmp(Rp, half) < 0) { bs->nbelow6++; if (bs->nb6ex < 6) { char s6[400]; g6enc(H, s6); snprintf(bs->below6[bs->nb6ex++], 480, "%s (c=%d, N_bad=%d, R'-c/2=%s)", s6, c, Nbad, Qs(Qsub(Rp, half))); } }
    if (D <= 5) { bs->t2i++; if (Qcmp(Rp, half) < 0) FAIL("[%s] Theorem 2(i)", label); }
    if (D <= 6) {
        bs->t2ii++; if (Nbad) bs->t2ii_bad++;
        if (Qcmp(Rp, Qsub(half, Qf(Nbad, 60))) < 0) FAIL("[%s] Theorem 2(ii) first inequality", label);
        /* the forest used in the proof */
        if (DC <= 3) { if (D > 4) FAIL("[%s] core max degree <= 3 but max degree > 4", label); }
        else if (Nbad == 0) {
            Q t = Qadd(sg, Qf(DC - 2, 1)); if (Qcmp(t, Qf(2, 1)) < 0) FAIL("[%s] (star) with a star fails", label);
            if (2 * radC > c - (DC - 2)) FAIL("[%s] forest lemma (star)", label);
        } else {
            /* greedy maximal set of bad vertices with disjoint closed core neighbourhoods */
            static char used[MAXV]; memset(used, 0, n);
            int Ws = 0;
            for (int v = 0; v < n; v++) if (core[v] && bad[v]) {
                int ok = !used[v]; for (int i = 0; i < d[v] && ok; i++) { int w = A(H, v, i); if (core[w] && used[w]) ok = 0; }
                if (ok) { Ws++; used[v] = 1; for (int i = 0; i < d[v]; i++) { int w = A(H, v, i); if (core[w]) used[w] = 1; } }
                /* count bad vertices within distance 2 */
                int cnt = 0; static int mark[MAXV]; static int stamp = 0; stamp++;
                for (int i = 0; i < d[v]; i++) { int x = A(H, v, i); if (!core[x]) continue;
                    if (bad[x] && mark[x] != stamp) { mark[x] = stamp; cnt++; }
                    for (int j = 0; j < d[x]; j++) { int y = A(H, x, j); if (y != v && core[y] && bad[y] && mark[y] != stamp) { mark[y] = stamp; cnt++; } } }
                if (cnt > 17) FAIL("[%s] a bad vertex sees %d bad vertices within distance 2", label, cnt);
            }
            if (18 * Ws < Nbad) FAIL("[%s] |W*| < Nbad/18", label);
            Q t = Qadd(sg, Qf(3 * Ws, 1)); if (Qcmp(t, Qf(2, 1)) < 0) FAIL("[%s] (star) with W* fails", label);
            if (2 * radC > c - 3 * Ws) FAIL("[%s] forest lemma (W*)", label);
        }
    }
    int budget = 0; for (int v = 0; v < n; v++) if (core[v]) budget += degC[v] - 2;
    if (D <= 8 && budget <= 10) {
        bs->t2iii++;
        if (5 * N[8] + 4 * N[7] + 3 * N[6] + 2 * N[5] + N[4] > 10) FAIL("[%s] budget arithmetic", label);
        if (D == 7 && (Qcmp(sg, Qf(-10, 9)) < 0 || DC < 6)) FAIL("[%s] Theorem 2(iii) Delta=7 step", label);
        if (N[8] == 2 && (Qcmp(sg, Qf(-2, 3)) < 0 || DC < 7)) FAIL("[%s] Theorem 2(iii) N8=2 step", label);
        if (N[8] == 1 && (Qcmp(sg, Qf(-8, 9)) < 0 || DC < 7)) FAIL("[%s] Theorem 2(iii) N8=1 step", label);
    }
    gfree(C);
}
static void bs_print(BagStats *b) {
    printf("  bags analysed: %lld ; by maximum degree:", b->nbags);
    for (int D = 0; D < 20; D++) if (b->byD[D]) printf(" D=%d:%lld", D, b->byD[D]);
    printf("\n  largest core: %d vertices, largest core radius: %d, largest N_bad: %d\n", b->maxcore, b->maxradC, b->maxNbad);
    printf("  tested: Thm 2(i) on %lld, Thm 2(ii) on %lld (N_bad > 0 on %lld), Thm 2(iii) on %lld\n", b->t2i, b->t2ii, b->t2ii_bad, b->t2iii);
    if (b->have_min) printf("  min R'(H) - rad(C) - 1 = %s ; equality cases: %lld", Qs(b->min_rad_slack), b->eq_rad);
    if (b->eq_rad) printf(" (core sizes %d..%d)", b->eq_minc, b->eq_maxc);
    if (b->have_min) printf("\n");
    for (int i = 0; i < b->neqex; i++) printf("    equality: %s\n", b->eqex[i]);
    printf("  min R'(H) - c/2 by max degree:");
    for (int D = 0; D < 20; D++) if (b->have_half[D]) printf(" D=%d:%s", D, Qs(b->min_half_slack[D]));
    printf("\n  max demand by degree:");
    for (int k = 3; k < 12; k++) if (Qsgn(b->maxdem[k]) > 0) printf(" %d:%s", k, Qs(b->maxdem[k]));
    printf("\n  min final charge of local maxima by degree:");
    for (int k = 3; k < 12; k++) if (b->have_final[k]) printf(" %d:%s", k, Qs(b->minfinal[k]));
    if (b->have_sg6) printf("\n  max degree <= 6: min of sum(g) + N_bad/30 = %s ; bags with R' < c/2: %lld", Qs(b->min_sg_nbad6), b->nbelow6);
    for (int i = 0; i < b->nb6ex; i++) printf("\n    max degree <= 6 and R' < c/2: %s", b->below6[i]);
    printf("\n");
}

/* ------------------------------------------------------------------ CPS Section 5 check (tree T, Lemma 5.1, path computation) */
typedef struct { ll tested, path_eq; ll bag_inherit, bag_inherit_ok; } TStats;
/* g connected, every vertex lies in at most two blocks.  Builds T as in CPS Section 5, checks
   rad(T) >= rad(g) (CPS Lemma 5.1) and R'(g) >= (d0-1)/2 + sum (di-2)/2 + (dk-1)/2 + sum R'(H_i).
   If every non-bridge edge of g is critical, checks that every H_i is a bag. */
static void check_T(const Graph *g, int radg, TStats *ts, const char *label) {
    int n = g->n;
    int nb = tarjan(g);
    if (nb == 0) return;
    for (int v = 0; v < n; v++) if (NCOMP[v] > 2) { FAIL("[%s] check_T called on a graph with a vertex in 3 blocks", label); return; }
    ts->tested++;
    static char BR[MAXV * MAXD]; memcpy(BR, ISBR, (size_t)n * MAXD); /* isbag() below calls tarjan() again */
    static int cid[MAXV], csz[MAXV], hasbr[MAXV], tid[MAXV], ttype[MAXV], tcomp[MAXV], rB[MAXV], ctr[MAXV], par[MAXV];
    for (int v = 0; v < n; v++) cid[v] = -1;
    int nc = 0;
    for (int s = 0; s < n; s++) if (cid[s] < 0) {
        int h = 0, t = 0; QU[t++] = s; cid[s] = nc;
        while (h < t) { int u = QU[h++]; for (int i = 0; i < g->deg[u]; i++) if (!BR[(size_t)u * MAXD + i]) { int w = A(g, u, i); if (cid[w] < 0) { cid[w] = nc; QU[t++] = w; } } }
        csz[nc] = t; nc++;
    }
    for (int v = 0; v < n; v++) { hasbr[v] = 0; for (int i = 0; i < g->deg[v]; i++) hasbr[v] += BR[(size_t)v * MAXD + i]; }
    /* criticality of g (every non-bridge edge) */
    int critical = 1;
    for (int u = 0; u < n && critical; u++) for (int i = 0; i < g->deg[u]; i++) { int w = A(g, u, i); if (u < w && !BR[(size_t)u * MAXD + i]) { if (Qsgn(delta_delete(g, u, w)) <= 0) { critical = 0; break; } } }
    /* radii of components; H_i */
    static char keep[MAXV]; static int nid[MAXV];
    static Q RpH[MAXV];
    for (int c = 0; c < nc; c++) {
        if (csz[c] < 2) continue;
        if (csz[c] < 3) { FAIL("[%s] 2-edge-connected component with 2 vertices", label); return; }
        for (int v = 0; v < n; v++) keep[v] = cid[v] == c;
        Graph *B = induced(g, keep, nid); int r, dd; raddiam(B, &r, &dd); rB[c] = r; gfree(B);
        for (int v = 0; v < n; v++) if (cid[v] == c) for (int i = 0; i < g->deg[v]; i++) keep[A(g, v, i)] = 1;
        Graph *Hc = induced(g, keep, nid);
        for (int v = 0; v < n; v++) if (keep[v] && cid[v] != c && Hc->deg[nid[v]] != 1) { FAIL("[%s] H_i has a non-core vertex of degree > 1", label); }
        RpH[c] = RprimeQ(Hc);
        if (critical) { char why[64]; ts->bag_inherit++; if (isbag(Hc, why)) ts->bag_inherit_ok++; else FAIL("[%s] H_i of a critical graph is not a bag (%s)", label, why); }
        gfree(Hc);
    }
    /* build T */
    int tn = 0;
    for (int v = 0; v < n; v++) { if (csz[cid[v]] == 1 || hasbr[v]) { tid[v] = tn; ttype[tn] = 0; tcomp[tn] = cid[v]; tn++; } else tid[v] = -1; }
    int tmax = tn; for (int c = 0; c < nc; c++) if (csz[c] >= 2) { int nv = 0; for (int v = 0; v < n; v++) nv += cid[v] == c && hasbr[v]; tmax += 1 + nv * rB[c] + 2 * (rB[c] + 1); }
    if (tmax >= MAXV) { FAIL("T too large"); return; }
    Graph *T = gnew(tmax);
    for (int u = 0; u < n; u++) for (int i = 0; i < g->deg[u]; i++) if (BR[(size_t)u * MAXD + i]) { int w = A(g, u, i); if (u < w) addedge(T, tid[u], tid[w]); }
    for (int c = 0; c < nc; c++) if (csz[c] >= 2) {
        int cv = tn++; ttype[cv] = 1; tcomp[cv] = c; ctr[c] = cv;
        for (int v = 0; v < n; v++) if (cid[v] == c && hasbr[v]) {
            int prev = cv; for (int s = 1; s < rB[c]; s++) { int x = tn++; ttype[x] = 2; tcomp[x] = c; addedge(T, prev, x); prev = x; }
            addedge(T, prev, tid[v]);
        }
        for (int leg = 0; leg < 2; leg++) { int prev = cv; for (int s = 0; s < rB[c] + 1; s++) { int x = tn++; ttype[x] = 3; tcomp[x] = c; addedge(T, prev, x); prev = x; } }
    }
    T->n = tn;
    /* is T a tree? */
    if (nedges(T) != tn - 1 || !connected(T)) { char s6[400]; g6enc(g, s6); FAIL("[%s] T is not a tree: %s tn=%d m=%d", label, s6, tn, nedges(T)); gfree(T); return; }
    /* longest path */
    bfs(T, 0, DIST); int a = 0; for (int x = 0; x < tn; x++) if (DIST[x] > DIST[a]) a = x;
    { for (int i = 0; i < tn; i++) { DIST[i] = -1; par[i] = -1; } int h = 0, t = 0; QU[t++] = a; DIST[a] = 0;
      while (h < t) { int u = QU[h++]; for (int i = 0; i < T->deg[u]; i++) { int w = A(T, u, i); if (DIST[w] < 0) { DIST[w] = DIST[u] + 1; par[w] = u; QU[t++] = w; } } } }
    int b = a; for (int x = 0; x < tn; x++) if (DIST[x] > DIST[b]) b = x;
    int l = DIST[b], radT = (l + 1) / 2;
    if (radT < radg) FAIL("[%s] CPS Lemma 5.1: rad(T)=%d < rad(G)=%d", label, radT, radg);
    /* walk the path b -> a */
    static int P[MAXV]; int pl = 0; for (int x = b; x >= 0; x = par[x]) P[pl++] = x;
    int k = 0, dcur = 0, dlist[512], clist[512];
    if (ttype[P[0]] == 3) dcur = 1;
    for (int i = 0; i + 1 < pl; i++) {
        int x = P[i], y = P[i + 1];
        if (ttype[x] == 0 && ttype[y] == 0) dcur++;
        if (ttype[y] == 1) { if (k >= 510) { FAIL("path too long"); gfree(T); return; } dlist[k] = dcur; clist[k] = tcomp[y]; k++; dcur = 0; }
    }
    if (ttype[P[pl - 1]] == 3) dcur = 1;
    dlist[k] = dcur;
    if (k == 0) { if (!(maxdeg(g) <= 2 && nedges(g) == n - 1)) FAIL("[%s] longest path of T avoids all centres but G is not a path", label); gfree(T); return; }
    int lsum = 0; for (int i = 0; i <= k; i++) lsum += dlist[i]; for (int i = 0; i < k; i++) lsum += 2 * rB[clist[i]];
    if (lsum != l) FAIL("[%s] l != sum d_i + 2 sum r_i (%d vs %d)", label, l, lsum);
    Q rhs = Qadd(Qf(dlist[0] - 1, 2), Qf(dlist[k] - 1, 2));
    for (int i = 1; i < k; i++) rhs = Qadd(rhs, Qf(dlist[i] - 2, 2));
    Q sdef = Qf(0, 1);
    for (int i = 0; i < k; i++) { rhs = Qadd(rhs, RpH[clist[i]]); sdef = Qadd(sdef, Qsub(RpH[clist[i]], Qf(rB[clist[i]] + 1, 1))); }
    Q Rg = RprimeQ(g);
    if (Qcmp(Rg, rhs) < 0) FAIL("[%s] CPS path computation: R'(G)=%s < %s", label, Qs(Rg), Qs(rhs));
    if (Qcmp(Qsub(rhs, Qf(l, 2)), sdef) != 0) FAIL("[%s] path bookkeeping", label);
    gfree(T);
}

/* ------------------------------------------------------------------ Theorem 1 machinery */
/* the reduction of the proof of Theorem 1: while a cut vertex has >= 3 components, delete the one
   chosen in CPS Lemma 2.4.  Checks Lemma 2.4 (radius kept), Lemma 2.5 (R' not increased),
   [Cut] and [BE].  Returns G'. */
static Graph *block_reduce(const Graph *g0, int *steps, int *lastalpha) {
    Graph *g = gcopy(g0); *steps = 0; *lastalpha = 0;
    static int comp[MAXV], dist[MAXV], nid[MAXV]; static char keep[MAXV];
    for (;;) {
        int v = -1, nc = 0;
        for (int x = 0; x < g->n; x++) { nc = comps_minus(g, x, comp); if (nc >= 3) { v = x; break; } }
        if (v < 0) break;
        int rad0, diam0; raddiam(g, &rad0, &diam0);
        bfs(g, v, dist);
        int rj[MAXD + 1]; for (int i = 0; i < nc; i++) rj[i] = 0;
        for (int u = 0; u < g->n; u++) if (u != v && dist[u] > rj[comp[u]]) rj[comp[u]] = dist[u];
        int j = 0; for (int i = 1; i < nc; i++) if (rj[i] < rj[j]) j = i;
        int beta = 0; for (int i = 0; i < g->deg[v]; i++) beta += comp[A(g, v, i)] == j;
        int alpha = g->deg[v] - beta;
        for (int u = 0; u < g->n; u++) keep[u] = (u == v) || comp[u] != j;
        Graph *GA = induced(g, keep, nid);
        for (int u = 0; u < g->n; u++) keep[u] = (u == v) || comp[u] == j;
        Graph *GB = induced(g, keep, nid);
        int radA, diamA; raddiam(GA, &radA, &diamA);
        if (radA != rad0) FAIL("CPS Lemma 2.4: radius changed %d -> %d", rad0, radA);
        if (Qcmp(RprimeQ(GA), RprimeQ(g)) > 0) FAIL("CPS Lemma 2.5 (reduction step)");
        long double R = randic(g), RA = randic(GA), RB = randic(GB);
        if (R < RA + RB + sqrtl(alpha + beta) - sqrtl(alpha) - sqrtl(beta) - 1e-12L) FAIL("[Cut] first inequality");
        if (RB < sqrtl(GB->n - 1) - 1e-12L) FAIL("[BE] Bollobas-Erdos");
        if (!(R > RA)) FAIL("[Cut]: R did not decrease");
        gfree(GB); gfree(g); g = GA; (*steps)++; *lastalpha = alpha;
    }
    return g;
}

typedef struct {
    ll ngraphs, in_a, in_b, in_any, d6;
    ll viol_i, viol_ii, tight_i, tight_ii, evenpaths;
    long double min_slack_R; int have_minR;
    ll cutv, cutv3, reduced;
    char tight_i_ex[12][400]; int ntie; char tight_ii_ex[12][400]; int ntiie;
    TStats ts;
} GStats;

static void check_graph(const Graph *g, GStats *st) {
    int n = g->n, m = nedges(g), D = maxdeg(g);
    static int comp[MAXV];
    char s6[400];
    st->ngraphs++;
    int rad, diam; raddiam(g, &rad, &diam);
    if (rad < 0) { FAIL("disconnected input"); return; }
    Q Rp = RprimeQ(g); long double R = randic(g);
    int s = 0, maxnc = 0, ncv;
    for (int v = 0; v < n; v++) { int sv = sval(g, v, comp, &ncv); if (sv > s) s = sv; if (ncv > maxnc) maxnc = ncv; }
    int ina = s <= 6, inb = m <= n + 5;
    st->in_a += ina; st->in_b += inb; st->in_any += ina || inb; st->d6 += D <= 6;
    /* Theorem 1 (i) -- tested on every graph */
    Q slack_i = Qsub(Rp, Qf(2 * rad - 1, 2));
    if (Qsgn(slack_i) < 0) { st->viol_i++; g6enc(g, s6); if (ina || inb) FAIL("Theorem 1(i) fails on %s", s6); else printf("note: R' < rad - 1/2 outside the class: %s\n", s6); }
    if (Qsgn(slack_i) == 0) { st->tight_i++; if (st->ntie < 12) { g6enc(g, st->tight_i_ex[st->ntie]); st->ntie++; } }
    /* Theorem 1 (ii) */
    int evenpath = (D <= 2 && m == n - 1 && n % 2 == 0 && n >= 4);
    if (evenpath) { st->evenpaths++; if (fabsl(R - (rad + sqrtl(2.0L) - 1.5L)) > 1e-9L) FAIL("even path value"); }
    else {
        long double sl = R - rad;
        if (sl < -1e-9L) { st->viol_ii++; g6enc(g, s6); if (ina || inb) FAIL("Theorem 1(ii) fails on %s", s6); else printf("note: R < rad outside the class: %s\n", s6); }
        if (fabsl(sl) <= 1e-9L) { st->tight_ii++; if (st->ntiie < 12) { g6enc(g, st->tight_ii_ex[st->ntiie]); st->ntiie++; } }
        if (!st->have_minR || sl < st->min_slack_R) { st->min_slack_R = sl; st->have_minR = 1; }
    }
    /* CPS Lemma 2.1 */
    if (2 * rad > n) FAIL("CPS 2.1 (a)");
    if (D >= 3 && 2 * rad > n - (D - 2)) FAIL("CPS 2.1 (b)");
    /* [Id] */
    if (n >= 2) {
        long double id = 0; for (int u = 0; u < n; u++) for (int i = 0; i < g->deg[u]; i++) { int w = A(g, u, i); if (u < w) { long double t = 1.0L / sqrtl(g->deg[u]) - 1.0L / sqrtl(g->deg[w]); id += t * t; } }
        if (fabsl(n - 2 * R - id) > 1e-9L) FAIL("[Id] identity");
        long double Rpd = (long double)Rp.n / (long double)Rp.d;
        if (n - 2 * R > (sqrtl(D) - 1) * (R - Rpd) + 1e-9L) FAIL("[Id] inequality");
    }
    /* CPS Lemma 2.5 for every cut vertex and every component */
    for (int v = 0; v < n; v++) {
        int nc = comps_minus(g, v, comp); if (nc < 2) continue;
        st->cutv++; if (nc >= 3) st->cutv3++;
        for (int K = 0; K < nc; K++) {
            /* degrees in G - K: only v loses neighbours */
            int lose = 0; for (int i = 0; i < g->deg[v]; i++) lose += comp[A(g, v, i)] == K;
            Q s2 = Qf(0, 1);
            for (int u = 0; u < n; u++) { if (u != v && comp[u] == K) continue;
                for (int i = 0; i < g->deg[u]; i++) { int w = A(g, u, i); if (w != v && comp[w] == K) continue; if (u < w) {
                    int du = g->deg[u] - (u == v ? lose : 0), dw = g->deg[w] - (w == v ? lose : 0);
                    s2 = Qadd(s2, Qf(1, du > dw ? du : dw)); } } }
            if (Qcmp(s2, Rp) > 0) FAIL("CPS Lemma 2.5");
        }
    }
    /* reduction, degree bounds in G', even-path step */
    Graph *gp = (Graph *)g; int steps = 0, lastalpha = 0;
    if (maxnc >= 3) {
        st->reduced++;
        gp = block_reduce(g, &steps, &lastalpha);
        int radp, diamp; raddiam(gp, &radp, &diamp);
        if (radp != rad) FAIL("reduction changed the radius");
        int Dp = maxdeg(gp), cyc = m - n + 1;
        if (Dp > s) FAIL("Delta(G') > s(G)");
        if (cyc <= 6 && Dp > cyc + 2) FAIL("Delta(G') > cyc(G)+2");
        if (Qcmp(RprimeQ(gp), Rp) > 0) FAIL("R'(G') > R'(G)");
        int np = gp->n, mp = nedges(gp), Dq = maxdeg(gp);
        if (Dq <= 2 && mp == np - 1 && np % 2 == 0 && np >= 4) {
            if (lastalpha != 2) FAIL("G' even path but last alpha = %d", lastalpha);
            if (R < randic(gp) + sqrtl(3.0L) - sqrtl(2.0L) - 1e-12L) FAIL("even path step of Theorem 1(ii)");
        }
        for (int v = 0; v < gp->n; v++) { int ncv2 = comps_minus(gp, v, comp); if (ncv2 > 2) FAIL("reduction left a vertex in 3 blocks"); }
    }
    check_T(gp, rad, &st->ts, "graph");
    if (gp != g) gfree(gp);
}
static void gs_print(GStats *st, int n) {
    printf("n=%d: connected graphs %lld ; s(G)<=6: %lld ; m<=n+5: %lld ; in the class of Theorem 1: %lld ; max degree <= 6: %lld\n",
           n, st->ngraphs, st->in_a, st->in_b, st->in_any, st->d6);
    printf("  Theorem 1(i)  R' >= rad - 1/2 : violations %lld (any graph) ; equality on %lld graphs\n", st->viol_i, st->tight_i);
    for (int i = 0; i < st->ntie; i++) printf("    equality R' = rad - 1/2: %s\n", st->tight_i_ex[i]);
    printf("  Theorem 1(ii) R >= rad (not even paths): violations %lld (any graph) ; equality on %lld graphs ; even paths %lld\n", st->viol_ii, st->tight_ii, st->evenpaths);
    for (int i = 0; i < st->ntiie; i++) printf("    equality R = rad: %s\n", st->tight_ii_ex[i]);
    if (st->have_minR) printf("  min (R - rad) over graphs that are not even paths: %.9Lf\n", st->min_slack_R);
    printf("  cut vertices tested for CPS 2.5: %lld (with >= 3 components: %lld) ; graphs reduced: %lld\n", st->cutv, st->cutv3, st->reduced);
    printf("  CPS Section 5 (tree T, Lemma 5.1, path computation) on %lld graphs with bridges ; H_i of critical graphs checked to be bags: %lld (bags: %lld)\n",
           st->ts.tested, st->ts.bag_inherit, st->ts.bag_inherit_ok);
}

/* ------------------------------------------------------------------ modes */
static const char *geng_cmd(void) { const char *e = getenv("GENG"); return e ? e : "nauty-geng"; }
static const char *labelg_cmd(void) { const char *e = getenv("LABELG"); return e ? e : "nauty-labelg"; }

static void mode_graphs(int n, const char *extra) {
    char cmd[512]; snprintf(cmd, sizeof cmd, "%s -c -q %s %d", geng_cmd(), extra ? extra : "", n);
    FILE *f = popen(cmd, "r"); if (!f) { perror("popen"); exit(1); }
    GStats st; memset(&st, 0, sizeof st);
    char line[256];
    while (fgets(line, sizeof line, f)) { line[strcspn(line, "\r\n")] = 0; Graph *g = g6dec(line); check_graph(g, &st); gfree(g); }
    pclose(f);
    printf("[%s]\n", cmd);
    gs_print(&st, n);
}

static void mode_bags(int c) {
    char cmd[512]; snprintf(cmd, sizeof cmd, "%s -c -q -d2 %d", geng_cmd(), c);
    FILE *f = popen(cmd, "r"); if (!f) { perror("popen"); exit(1); }
    char lcmd[512]; snprintf(lcmd, sizeof lcmd, "%s -q 2>/dev/null | sort -u | wc -l | sed 's/^/  bags up to isomorphism (labelg): /'", labelg_cmd());
    fflush(stdout);
    FILE *lg = popen(lcmd, "w");
    BagStats bs; bs_init(&bs);
    ll ncore = 0, nbr = 0, cand = 0, nb = 0;
    const int L = 2520; /* degrees <= 9 */
    char line[256];
    while (fgets(line, sizeof line, f)) {
        line[strcspn(line, "\r\n")] = 0; Graph *C = g6dec(line); ncore++;
        if (!bridgeless_conn(C)) { gfree(C); continue; }
        nbr++;
        int ed[64][2], m = 0;
        for (int u = 0; u < c; u++) for (int i = 0; i < C->deg[u]; i++) { int w = A(C, u, i); if (u < w) { ed[m][0] = u; ed[m][1] = w; m++; } }
        for (int S = 0; S < (1 << c); S++) {
            cand++;
            int d[16]; for (int v = 0; v < c; v++) d[v] = C->deg[v] + ((S >> v) & 1);
            int ok = 1;
            for (int e = 0; e < m && ok; e++) {
                int v = ed[e][0], w = ed[e][1];
                ll ch = -(L / (d[v] > d[w] ? d[v] : d[w]));
                for (int t = 0; t < 2; t++) {
                    int a = t ? w : v, b = t ? v : w, da = d[a];
                    for (int i = 0; i < C->deg[a]; i++) { int x = A(C, a, i); if (x == b) continue; int dx = d[x];
                        int m0 = da > dx ? da : dx, m1 = (da - 1) > dx ? (da - 1) : dx; ch += L / m1 - L / m0; }
                    if ((S >> a) & 1) { int m0 = da > 1 ? da : 1, m1 = (da - 1) > 1 ? (da - 1) : 1; ch += L / m1 - L / m0; }
                }
                if (ch <= 0) ok = 0;
            }
            if (!ok) continue;
            nb++;
            int np = __builtin_popcount(S);
            Graph *H = gnew(c + np); for (int e = 0; e < m; e++) addedge(H, ed[e][0], ed[e][1]);
            int k = c; for (int v = 0; v < c; v++) if ((S >> v) & 1) addedge(H, v, k++);
            char lab[64]; snprintf(lab, sizeof lab, "bag c=%d #%lld", c, nb);
            analyse_bag(H, &bs, lab);
            char s6[400]; g6enc(H, s6); fprintf(lg, "%s\n", s6);
            gfree(H);
        }
        gfree(C);
    }
    pclose(f);
    printf("core size %d: connected graphs with min degree >= 2: %lld ; bridgeless: %lld ; (core, pendant set) pairs: %lld\n", c, ncore, nbr, cand);
    printf("  bags (core up to isomorphism, labelled pendant set): %lld\n", nb);
    fflush(stdout);
    pclose(lg);
    fflush(stdout);
    bs_print(&bs);
}

/* local configurations: dynamic programme over degrees 3..8 */
static void mode_local(void) {
    /* M[d][l][h] = max demand of a d-vertex with l lower and h >= 1 higher neighbours; feas flags */
    static Q M[10][10][10], Mnb[10][10][10]; static int feas[10][10][10], feasnb[10][10][10];
    static Q Fm[10][10]; static int fF[10][10];
    memset(feas, 0, sizeof feas); memset(feasnb, 0, sizeof feasnb); memset(fF, 0, sizeof fF);
    printf("local configurations (a vertex, its numbers of lower/equal/higher neighbours, the degrees of its lower\n"
           "neighbours, and for each lower neighbour the worst demand allowed by (C1) and by the table so far)\n");
    for (int d = 3; d <= 8; d++) {
        for (int l = 1; l <= d; l++) for (int p = 0; p <= 1 && p <= l; p++) {
            int q = l - p; int K = d - 3; /* lower core degrees 3..d-1 */
            int a[10] = {0};
            /* worst demand from a lower neighbour of degree k, and whether only bad configs reach it */
            Q Ak[10]; int okk[10]; Q Aknb[10]; int oknb[10];
            for (int k = 3; k < d; k++) {
                okk[k] = 0; oknb[k] = 0; Ak[k] = Qf(0, 1); Aknb[k] = Qf(0, 1);
                for (int l2 = 1; l2 <= k; l2++) {
                    /* (C1): l2/(k(k-1)) + l/(d(d-1)) > 1/(d-1) */
                    Q lhs = Qadd(Qf(l2, (ll)k * (k - 1)), Qf(l, (ll)d * (d - 1)));
                    if (Qcmp(lhs, Qf(1, d - 1)) <= 0) continue;
                    for (int h2 = 1; h2 + l2 <= k; h2++) {
                        if (feas[k][l2][h2]) { if (!okk[k] || Qcmp(M[k][l2][h2], Ak[k]) > 0) Ak[k] = M[k][l2][h2]; okk[k] = 1; }
                        if (feasnb[k][l2][h2]) { if (!oknb[k] || Qcmp(Mnb[k][l2][h2], Aknb[k]) > 0) Aknb[k] = Mnb[k][l2][h2]; oknb[k] = 1; }
                    }
                }
            }
            /* enumerate compositions a[3..d-1] summing to q */
            int nk = K; int idx[10]; for (int i = 0; i < 10; i++) idx[i] = 0;
            (void)nk;
            /* recursive enumeration via odometer */
            int tot;
            for (;;) {
                tot = 0; for (int k = 3; k < d; k++) tot += a[k];
                if (tot == q) {
                    int ok = 1; Q pay = Qf(0, 1);
                    for (int k = 3; k < d; k++) if (a[k]) { if (!okk[k]) ok = 0; else pay = Qadd(pay, Qmuli(Ak[k], a[k])); }
                    if (ok) {
                        for (int h = 0; h + l <= d; h++) {
                            Q prec = Qsub(Qf(l - h, d), pay);
                            int isbad = (d == 5 && l == 2 && p == 0 && a[3] == 2 && h == 3);
                            if (h >= 1) {
                                Q dem = Qsgn(prec) < 0 ? Qdivi(Qsub(Qf(0, 1), prec), h) : Qf(0, 1);
                                if (!feas[d][l][h] || Qcmp(dem, M[d][l][h]) > 0) M[d][l][h] = dem;
                                feas[d][l][h] = 1;
                                if (!isbad) { if (!feasnb[d][l][h] || Qcmp(dem, Mnb[d][l][h]) > 0) Mnb[d][l][h] = dem; feasnb[d][l][h] = 1; }
                            } else {
                                if (!fF[d][l] || Qcmp(prec, Fm[d][l]) < 0) Fm[d][l] = prec;
                                fF[d][l] = 1;
                                if (d == 7 && Qcmp(prec, Qf(-5 * l, 63)) < 0) FAIL("local (D7) local max");
                                if (d == 8) {
                                    Q bnd = Qsub(Qsub(Qsub(Qf(-l, 24), Qf(19 * a[7], 42)), Qf(a[6], 18)), Qf(a[5], 90));
                                    if (Qcmp(prec, bnd) < 0) FAIL("local (D8)");
                                }
                            }
                        }
                    }
                }
                /* next composition */
                int k = 3;
                while (k < d) { a[k]++; tot = 0; for (int j = 3; j < d; j++) tot += a[j]; if (tot <= q) break; a[k] = 0; k++; }
                if (k >= d) break;
            }
            (void)idx;
        }
        /* print */
        for (int l = 1; l <= d; l++) {
            int any = 0; for (int h = 0; h + l <= d; h++) any |= (h ? feas[d][l][h] : fF[d][l]);
            if (!any) { printf("  d=%d l=%d: impossible\n", d, l); continue; }
            Q mx = Qf(0, 1); printf("  d=%d l=%d: max demand by h:", d, l);
            for (int h = 1; h + l <= d; h++) if (feas[d][l][h]) { printf(" h=%d:%s", h, Qs(M[d][l][h])); mx = Qmax(mx, M[d][l][h]); }
            if (fF[d][l]) printf(" ; h=0: min final charge %s", Qs(Fm[d][l]));
            printf("\n");
        }
        Q mx = Qf(0, 1), mxnb = Qf(0, 1); Q mnF = Qf(1000, 1); int hasF = 0;
        for (int l = 1; l <= d; l++) { for (int h = 1; h + l <= d; h++) { if (feas[d][l][h]) mx = Qmax(mx, M[d][l][h]); if (feasnb[d][l][h]) mxnb = Qmax(mxnb, Mnb[d][l][h]); } if (fF[d][l]) { mnF = Qmin(mnF, Fm[d][l]); hasF = 1; } }
        printf("  degree %d: max demand %s ; max demand excluding the bad type %s", d, Qs(mx), Qs(mxnb));
        if (hasF) printf(" ; min final charge at a local maximum %s", Qs(mnF));
        printf("\n");
        Q hand[9] = {{0,1},{0,1},{0,1},{1,6},{1,6},{8,45},{2,9},{13,21},{0,1}};
        if (d <= 7 && Qcmp(mx, hand[d]) > 0) FAIL("local demand bound for degree %d exceeds the hand value", d);
        if (d == 5 && Qcmp(mxnb, Qf(1, 6)) > 0) FAIL("local: non-bad 5-vertex demand > 1/6");
        if (d == 3 || d == 4) if (Qcmp(mxnb, Qf(1, 6)) > 0) FAIL("local: demand > 1/6 for degree %d", d);
        if ((d == 4 || d == 5) && hasF && Qsgn(mnF) < 0) FAIL("local: negative local maximum of degree %d", d);
        if (d == 6 && hasF && Qcmp(mnF, Qf(-1, 15)) < 0) FAIL("local: 6-vertex local maximum below -1/15");
        if (d == 7 && hasF && Qcmp(mnF, Qf(-5, 9)) < 0) FAIL("local: 7-vertex local maximum below -5/9");
        if (d == 4) for (int l = 2; l <= 4; l++) for (int h = 1; h + l <= 4; h++) if (feas[4][l][h] && Qsgn(M[4][l][h]) > 0) FAIL("local: deficient 4-vertex with l > 1");
    }
}

/* the Z-W-X family */
static Graph *zwx(int z) {
    int n = 5 * z + 2 * z; Graph *g = gnew(n);
    for (int i = 0; i < 2 * z; i++) for (int t = 0; t < 3; t++) addedge(g, z + i, (i / 2 + t) % z);
    for (int i = 0; i < 2 * z; i++) { addedge(g, 3 * z + i, z + i); addedge(g, 3 * z + i, z + (i + 1) % (2 * z)); addedge(g, 3 * z + i, 5 * z + i); }
    return g;
}
static void mode_sharp(void) {
    printf("Z-W-X family: z vertices of degree 6 (Z), 2z of degree 5 (W, all bad), 2z of degree 3 (X) each with a pendant\n");
    int zs[] = {3, 4, 5, 6, 8, 10, 20, 40, 80};
    for (unsigned t = 0; t < sizeof zs / sizeof zs[0]; t++) {
        int z = zs[t]; Graph *H = zwx(z); char why[64];
        int bag = isbag(H, why);
        int c = 5 * z; Q Rp = RprimeQ(H);
        char keep[MAXV]; int nid[MAXV]; for (int v = 0; v < H->n; v++) keep[v] = H->deg[v] >= 2;
        Graph *C = induced(H, keep, nid); int r, dd; raddiam(C, &r, &dd); gfree(C);
        Q target = Qsub(Qf(c, 2), Qf(2 * z, 60));
        printf("  z=%d: c=%d, N_bad=%d, bag: %s, R'(H)=%s, c/2 - N_bad/60 = %s, c/2 = %s, rad(C)=%d\n", z, c, 2 * z, bag ? "yes" : why, Qs(Rp), Qs(target), Qs(Qf(c, 2)), r);
        if (!bag || Qcmp(Rp, target) != 0) FAIL("Z-W-X z=%d", z);
        if (Qcmp(Rp, Qf(r + 1, 1)) < 0) FAIL("Z-W-X bag inequality z=%d", z);
        if (z <= 10) { BagStats bs; bs_init(&bs); char lab[32]; snprintf(lab, 32, "zwx%d", z); analyse_bag(H, &bs, lab); }
        gfree(H);
    }
}

/* random graphs */
static unsigned long long RS;
static unsigned rnd(void) { RS ^= RS << 13; RS ^= RS >> 7; RS ^= RS << 17; return (unsigned)(RS >> 11); }
static int rndint(int a, int b) { return a + (int)(rnd() % (unsigned)(b - a + 1)); }

/* critical reduction: delete non-critical non-bridge edges and extra components at cut vertices */
static Graph *critical_reduce(Graph *g) {
    static int comp[MAXV], nid[MAXV], cs[MAXD + 2]; static char keep[MAXV];
    for (;;) {
        int changed = 0;
        tarjan(g);
        int start = rndint(0, g->n - 1);
        for (int t = 0; t < g->n && !changed; t++) {
            int v = (start + t) % g->n;
            if (NCOMP[v] >= 3) {
                int nc = comps_minus(g, v, comp);
                for (int i = 0; i < nc; i++) cs[i] = 0;
                for (int u = 0; u < g->n; u++) if (u != v) cs[comp[u]]++;
                int j = rndint(0, nc - 1);
                for (int u = 0; u < g->n; u++) keep[u] = (u == v) || comp[u] != j;
                Graph *h = induced(g, keep, nid); gfree(g); g = h; changed = 1;
            }
        }
        if (changed) continue;
        int nb = tarjan(g); (void)nb;
        int m = nedges(g); if (m == 0) break;
        int st = rndint(0, g->n - 1);
        for (int t = 0; t < g->n && !changed; t++) {
            int u = (st + t) % g->n;
            for (int i = 0; i < g->deg[u]; i++) { int w = A(g, u, i); if (ISBR[(size_t)u * MAXD + i]) continue;
                if (Qsgn(delta_delete(g, u, w)) <= 0) { deledge(g, u, w); changed = 1; break; } }
        }
        if (!changed) break;
    }
    return g;
}
static void extract_bags(const Graph *g, BagStats *bs, const char *label) {
    int n = g->n; if (n < 3) return;
    tarjan(g);
    static char BR[MAXV * MAXD]; memcpy(BR, ISBR, (size_t)n * MAXD); /* analyse_bag() calls tarjan() again */
    static int cid[MAXV], nid[MAXV]; static char keep[MAXV];
    for (int v = 0; v < n; v++) cid[v] = -1;
    int nc = 0;
    for (int s = 0; s < n; s++) if (cid[s] < 0) {
        int h = 0, t = 0; QU[t++] = s; cid[s] = nc;
        while (h < t) { int u = QU[h++]; for (int i = 0; i < g->deg[u]; i++) if (!BR[(size_t)u * MAXD + i]) { int w = A(g, u, i); if (cid[w] < 0) { cid[w] = nc; QU[t++] = w; } } }
        if (t >= 3) {
            for (int v = 0; v < n; v++) keep[v] = cid[v] == nc;
            for (int v = 0; v < n; v++) if (cid[v] == nc) for (int i = 0; i < g->deg[v]; i++) keep[A(g, v, i)] = 1;
            Graph *H = induced(g, keep, nid); analyse_bag(H, bs, label); gfree(H);
        }
        nc++;
    }
}
static int canadd(Graph *g, int u, int v, int D) { return u != v && g->deg[u] < D && g->deg[v] < D && !hasedge(g, u, v); }
static Graph *random_graph(int kind, int *Dout) {
    Graph *g = NULL; int D = 6;
    if (kind == 0 || kind == 4) { /* random graph with max degree D, then pendant paths */
        D = (kind == 0) ? 6 : rndint(7, 8);
        int n = rndint(8, 70); g = gnew(n + 40);
        g->n = n;
        for (int v = 1; v < n; v++) { int u; int tries = 0; do { u = rndint(0, v - 1); } while (g->deg[u] >= D - 1 && ++tries < 100);
            if (g->deg[u] >= D) { for (u = v - 1; u > 0 && g->deg[u] >= D; u--) ; }
            addedge(g, u, v); }
        int extra = rndint(n / 2, 3 * n);
        for (int t = 0; t < extra; t++) { int u = rndint(0, n - 1), v = rndint(0, n - 1); if (canadd(g, u, v, D - (rnd() % 3 == 0))) addedge(g, u, v); }
        int np = rndint(0, n / 2);
        for (int t = 0; t < np && g->n < n + 40; t++) { int u = rndint(0, g->n - 1); if (g->deg[u] < D) { int x = g->n++; g->deg[x] = 0; addedge(g, u, x); } }
    } else if (kind == 1 || kind == 5) { /* perturbed Z-W-X */
        D = (kind == 1) ? 6 : 8;
        int z = rndint(3, 14); Graph *h = zwx(z); g = gnew(h->n + 30); g->n = h->n;
        for (int u = 0; u < h->n; u++) for (int i = 0; i < h->deg[u]; i++) { int w = A(h, u, i); if (u < w) addedge(g, u, w); }
        gfree(h);
        int ops = rndint(0, 6);
        for (int t = 0; t < ops; t++) {
            int u = rndint(0, g->n - 1);
            if (rnd() % 2 && g->deg[u] > 0) { int w = A(g, u, rndint(0, g->deg[u] - 1)); deledge(g, u, w); if (!connected(g)) addedge(g, u, w); }
            else { int v = rndint(0, g->n - 1); if (canadd(g, u, v, D)) addedge(g, u, v); }
        }
        if (rnd() % 2) { int u = rndint(0, g->n - 1); if (g->deg[u] < D && g->n < MAXV) { int x = g->n++; g->deg[x] = 0; addedge(g, u, x); } }
    } else if (kind == 2) { /* tree plus at most 6 edges, max degree up to 30 */
        D = rndint(3, 30); int n = rndint(6, 80); g = gnew(n); g->n = n;
        for (int v = 1; v < n; v++) { int u, tries = 0; do { u = rndint(0, v - 1); } while (g->deg[u] >= D && ++tries < 200); if (g->deg[u] >= D) u = v - 1; addedge(g, u, v); }
        int k = rndint(0, 6), added = 0, tries = 0;
        while (added < k && tries++ < 1000) { int u = rndint(0, n - 1), v = rndint(0, n - 1); if (u != v && !hasedge(g, u, v) && g->deg[u] < MAXD - 1 && g->deg[v] < MAXD - 1) { addedge(g, u, v); added++; } }
        D = maxdeg(g);
    } else if (kind == 6 || kind == 7) { /* degree-layered random graphs: edges mostly join different target degrees */
        int Dm = (kind == 6) ? 6 : 8;
        int N = rndint(8, 90); g = gnew(2 * N + 2); g->n = N;
        int t[400], pend[400], stub[4000], ns = 0;
        int w3 = rndint(1, 6), w4 = rndint(0, 4), w5 = rndint(0, 6), w6 = rndint(1, 6), w7 = (Dm > 6) ? rndint(0, 4) : 0, w8 = (Dm > 6) ? rndint(0, 3) : 0;
        int W = w3 + w4 + w5 + w6 + w7 + w8;
        for (int v = 0; v < N; v++) {
            int r = rndint(1, W);
            t[v] = r <= w3 ? 3 : r <= w3 + w4 ? 4 : r <= w3 + w4 + w5 ? 5 : r <= w3 + w4 + w5 + w6 ? 6 : r <= W - w8 ? 7 : 8;
            pend[v] = (t[v] == 3) ? 1 : (rnd() % 3 == 0);
            for (int i = 0; i < t[v] - pend[v]; i++) stub[ns++] = v;
        }
        (void)stub; (void)ns;
        /* greedy: higher target degree first, each vertex is joined to random vertices of lower target degree */
        int ordv[400], cap[400]; for (int v = 0; v < N; v++) { ordv[v] = v; cap[v] = t[v] - pend[v]; }
        for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) if (t[ordv[b]] > t[ordv[a]] || (t[ordv[b]] == t[ordv[a]] && rnd() % 2)) { int x = ordv[a]; ordv[a] = ordv[b]; ordv[b] = x; }
        for (int a = 0; a < N; a++) {
            int v = ordv[a];
            for (int tries = 0; cap[v] > 0 && tries < 400; tries++) {
                int u = rndint(0, N - 1);
                if (u == v || cap[u] <= 0 || hasedge(g, u, v)) continue;
                if (t[u] > t[v]) continue;
                if (t[u] == t[v] && rnd() % 6) continue;
                addedge(g, u, v); cap[u]--; cap[v]--;
            }
        }
        for (int v = 0; v < N; v++) if (pend[v]) { int x = g->n++; g->deg[x] = 0; addedge(g, v, x); }
        /* keep the component of vertex 0 */
        bfs(g, 0, DIST); { static char keep[MAXV]; static int nid[MAXV]; for (int v = 0; v < g->n; v++) keep[v] = DIST[v] >= 0; Graph *h = induced(g, keep, nid); gfree(g); g = h; }
        D = maxdeg(g);
    } else if (kind == 8) { /* small kernel with cyclomatic number <= 6, subdivided, pendants; max degree <= 8 */
        int k = rndint(2, 10); g = gnew(4 * k + 40); g->n = k;
        for (int v = 1; v < k; v++) addedge(g, rndint(0, v - 1), v);
        int extra = rndint(1, 6), tries = 0;
        while (extra > 0 && tries++ < 200) { int u = rndint(0, k - 1), v = rndint(0, k - 1); if (u != v && g->deg[u] < 7 && g->deg[v] < 7) {
            if (!hasedge(g, u, v)) { addedge(g, u, v); extra--; }
            else { int x = g->n++; g->deg[x] = 0; addedge(g, u, x); addedge(g, x, v); extra--; } } }
        /* subdivide some kernel edges once */
        int m0 = 0, eu[200], ev[200];
        for (int u = 0; u < k; u++) for (int i = 0; i < g->deg[u]; i++) { int w = A(g, u, i); if (u < w && w < k) { eu[m0] = u; ev[m0] = w; m0++; } }
        for (int e = 0; e < m0; e++) if (rnd() % 2) { deledge(g, eu[e], ev[e]); int x = g->n++; g->deg[x] = 0; addedge(g, eu[e], x); addedge(g, x, ev[e]); }
        int n1 = g->n;
        for (int v = 0; v < n1; v++) if (g->deg[v] < 8 && (g->deg[v] == 2 || rnd() % 2)) { int x = g->n++; g->deg[x] = 0; addedge(g, v, x); }
        D = maxdeg(g);
    } else { /* kind 3: tree of subcubic blocks glued at cut vertices of high degree */
        int nb = rndint(2, 25); g = gnew(nb * 12 + 2); g->n = 1;
        for (int b = 0; b < nb; b++) {
            int at = rndint(0, g->n - 1); if (g->deg[at] > MAXD - 4) at = g->n - 1;
            int type = rndint(0, 3);
            if (type == 0) { int x = g->n++; g->deg[x] = 0; addedge(g, at, x); }
            else if (type == 1 || type == 2) { /* cycle with chords keeping block degrees <= 3 */
                int L = rndint(3, 9); int base = g->n; g->n += L - 1; for (int i = base; i < g->n; i++) g->deg[i] = 0;
                int cyc[12]; cyc[0] = at; for (int i = 1; i < L; i++) cyc[i] = base + i - 1;
                int bd[12] = {0};
                for (int i = 0; i < L; i++) { addedge(g, cyc[i], cyc[(i + 1) % L]); bd[i] += 1; bd[(i + 1) % L] += 1; }
                if (type == 2) for (int t = 0; t < 3; t++) { int i = rndint(0, L - 1), j = rndint(0, L - 1); if (i != j && bd[i] < 3 && bd[j] < 3 && !hasedge(g, cyc[i], cyc[j])) { addedge(g, cyc[i], cyc[j]); bd[i]++; bd[j]++; } }
            } else { /* K4 */
                int base = g->n; g->n += 3; for (int i = base; i < g->n; i++) g->deg[i] = 0;
                int v4[4] = {at, base, base + 1, base + 2};
                for (int i = 0; i < 4; i++) for (int j = i + 1; j < 4; j++) addedge(g, v4[i], v4[j]);
            }
        }
        D = maxdeg(g);
    }
    *Dout = D; return g;
}
static void mode_random(unsigned long long seed, int count, int kind) {
    RS = seed * 2654435761ULL + 12345; for (int i = 0; i < 10; i++) rnd();
    BagStats bs; bs_init(&bs); TStats ts; memset(&ts, 0, sizeof ts);
    ll thm1 = 0, tight1 = 0; static int comp[MAXV];
    const char *names[] = {"random graphs, max degree <= 6, plus pendants", "perturbed Z-W-X graphs, max degree <= 6",
                           "trees plus at most 6 edges, max degree <= 30", "trees of subcubic blocks (s(G) <= 6), cut vertices of any degree",
                           "random graphs, max degree 7 or 8, plus pendants", "perturbed Z-W-X graphs, max degree <= 8",
                           "degree-layered random graphs, max degree <= 6", "degree-layered random graphs, max degree <= 8",
                           "subdivided kernels with cyclomatic number <= 6, max degree <= 8"};
    for (int it = 0; it < count; it++) {
        int D; Graph *g = random_graph(kind, &D);
        if (!connected(g)) { gfree(g); continue; }
        /* Theorem 1 directly, when G is in the class */
        int n = g->n, m = nedges(g), s = 0, ncv;
        for (int v = 0; v < n; v++) { int sv = sval(g, v, comp, &ncv); if (sv > s) s = sv; }
        if (s <= 6 || m <= n + 5) {
            thm1++;
            int rad, diam; raddiam(g, &rad, &diam);
            Q sl = Qsub(RprimeQ(g), Qf(2 * rad - 1, 2));
            if (Qsgn(sl) < 0) { char s6[400]; g6enc(g, s6); FAIL("random Theorem 1(i) %s", s6); }
            if (Qsgn(sl) == 0) tight1++;
            int Dg = maxdeg(g);
            int evenpath = (Dg <= 2 && m == n - 1 && n % 2 == 0 && n >= 4);
            if (!evenpath && randic(g) < rad - 1e-9L) FAIL("random Theorem 1(ii)");
        }
        char lab[64]; snprintf(lab, sizeof lab, "random seed %llu kind %d graph %d", seed, kind, it);
        g = critical_reduce(g);
        if (g->n >= 3) {
            int rad, diam; raddiam(g, &rad, &diam);
            check_T(g, rad, &ts, lab);
            extract_bags(g, &bs, lab);
        }
        gfree(g);
    }
    printf("random: seed %llu, %d graphs, kind %d: %s\n", seed, count, kind, names[kind]);
    printf("  Theorem 1 tested directly on %lld graphs in its class (equality R' = rad - 1/2 on %lld)\n", thm1, tight1);
    printf("  critical reductions: CPS Section 5 checked on %lld ; H_i checked to be bags: %lld\n", ts.tested, ts.bag_inherit_ok);
    bs_print(&bs);
}

static void mode_all(int full) {
    printf("== 1. Theorem 1 and the lemmas used in its proof: all connected graphs with 2..9 vertices ==\n");
    for (int n = 2; n <= 9; n++) mode_graphs(n, "");
    printf("\n== 2. The same checks on all connected graphs with 10 vertices and maximum degree <= 6 ==\n");
    mode_graphs(10, "-D6");
    if (full) { printf("\n== 2a. The same checks on all connected graphs with 10 vertices ==\n"); mode_graphs(10, ""); }
    printf("\n== 3. All bags whose core has 3..9 vertices: bag axioms, (B0), (B1), (C1)/(C2), local facts, discharging, Theorem 2 ==\n");
    for (int c = 3; c <= 9; c++) mode_bags(c);
    printf("\n== 4. Discharging bounds over all local configurations allowed by (C1) ==\n");
    mode_local();
    printf("\n== 5. Sharpness of Theorem 2(ii): the Z-W-X family ==\n");
    mode_sharp();
    printf("\n== 6. Random graphs: Theorem 1 directly; critical reduction; CPS Section 5; extracted bags ==\n");
    int counts[9] = {5000, 20000, 5000, 5000, 5000, 20000, 20000, 20000, 20000};
    for (int k = 0; k <= 8; k++) mode_random(100 + k, counts[k], k);
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: see the header of rrverify.c\n"); return 1; }
    if (!strcmp(argv[1], "graphs") && argc >= 3) mode_graphs(atoi(argv[2]), argc >= 4 ? argv[3] : "");
    else if (!strcmp(argv[1], "bags") && argc >= 3) mode_bags(atoi(argv[2]));
    else if (!strcmp(argv[1], "local")) mode_local();
    else if (!strcmp(argv[1], "all")) mode_all(argc >= 3 && !strcmp(argv[2], "full"));
    else if (!strcmp(argv[1], "sharp")) mode_sharp();
    else if (!strcmp(argv[1], "random") && argc >= 5) mode_random(strtoull(argv[2], 0, 10), atoi(argv[3]), atoi(argv[4]));
    else { fprintf(stderr, "bad arguments\n"); return 1; }
    printf("failed checks: %lld\n", FAILS);
    fflush(stdout);
    return FAILS ? 3 : 0;
}
