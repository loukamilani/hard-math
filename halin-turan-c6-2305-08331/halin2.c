// Halin graphs C6-free search with incremental pruning.
// Ordered trees in preorder (Lukasiewicz sequence): root >= 3 children, other internal >= 2 children.
// Halin graph: tree + cycle through leaves in preorder (cyclic).
// Prune whenever partial graph (tree edges so far + edges between consecutive generated leaves) has a C6 through newest vertex.
// Usage: halin2 N  -> prints C6-free Halin graphs (rooted representations) with N vertices; summary on stderr.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 64
int N;
int cc[MAXN], par[MAXN];
int nb[MAXN][MAXN], dg[MAXN];
int stk[MAXN], rem[MAXN];
long long nodes = 0, found = 0;
int bestL = -1;
long long cntL[MAXN];
static int onp[MAXN];
static int tgt;
static int dfs(int v, int depth) { // path from tgt to v with 'depth' edges; find closing to tgt at depth 5
    for (int k = 0; k < dg[v]; k++) {
        int w = nb[v][k];
        if (depth == 5) { if (w == tgt) return 1; continue; }
        if (onp[w]) continue;
        onp[w] = 1;
        int r = dfs(w, depth + 1);
        onp[w] = 0;
        if (r) return 1;
    }
    return 0;
}
static int c6_through(int v) { tgt = v; onp[v] = 1; int r = dfs(v, 0); onp[v] = 0; return r; }
static void addE(int a, int b) { nb[a][dg[a]++] = b; nb[b][dg[b]++] = a; }
static void delE(int a, int b) { dg[a]--; dg[b]--; }
// state: pos = next node index, sp = stack size, lastLeaf, firstLeaf, nleaves
static void gen(int pos, int sp, int slots, int lastLeaf, int firstLeaf, int nl) {
    nodes++;
    if (pos == N) {
        if (slots != 0) return;
        // close the leaf cycle
        addE(lastLeaf, firstLeaf);
        int bad = c6_through(lastLeaf) || c6_through(firstLeaf);
        if (!bad) {
            found++; cntL[nl]++;
            if (nl > bestL) bestL = nl;
            printf("C6FREE n=%d leaves=%d edges=%d seq=", N, nl, N - 1 + nl);
            for (int i = 0; i < N; i++) printf("%d,", cc[i]);
            printf("\n"); fflush(stdout);
        }
        delE(lastLeaf, firstLeaf);
        return;
    }
    if (slots <= 0 || slots > N - pos) return;
    // determine parent of node pos
    int p = -1, sp2 = sp;
    int savedRem = 0, popped[MAXN], npop = 0;
    if (pos > 0) {
        while (rem[stk[sp2 - 1]] == 0) { sp2--; }
        p = stk[sp2 - 1];
        rem[p]--;
    }
    int cmin = (pos == 0) ? 3 : 2;
    // option leaf
    {
        cc[pos] = 0;
        if (p >= 0) addE(p, pos);
        int addedLeafEdge = 0;
        if (lastLeaf >= 0) { addE(lastLeaf, pos); addedLeafEdge = 1; }
        if (!(pos > 0 && c6_through(pos)))
            gen(pos + 1, sp2, slots - 1, pos, firstLeaf < 0 ? pos : firstLeaf, nl + 1);
        if (addedLeafEdge) delE(lastLeaf, pos);
        if (p >= 0) delE(p, pos);
    }
    // option internal
    int oldtop = stk[sp2];
    for (int c = cmin; slots - 1 + c <= N - pos - 1; c++) {
        cc[pos] = c;
        if (p >= 0) addE(p, pos);
        stk[sp2] = pos; rem[pos] = c;
        if (!(pos > 0 && c6_through(pos)))
            gen(pos + 1, sp2 + 1, slots - 1 + c, lastLeaf, firstLeaf, nl);
        if (p >= 0) delE(p, pos);
    }
    stk[sp2] = oldtop;
    if (p >= 0) rem[p]++;
}
int main(int argc, char **argv) {
    N = atoi(argv[1]);
    for (int i = 0; i < MAXN; i++) dg[i] = 0;
    gen(0, 0, 1, -1, -1, 0);
    fprintf(stderr, "N=%d searchnodes=%lld c6free=%lld bestLeaves=%d threshold3(n-1)/5=%.2f leafcounts:", N, nodes, found, bestL, 3.0 * (N - 1) / 5);
    for (int l = 0; l < MAXN; l++) if (cntL[l]) fprintf(stderr, " %d:%lld", l, cntL[l]);
    fprintf(stderr, "\n");
    return 0;
}
