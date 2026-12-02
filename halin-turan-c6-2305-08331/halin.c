// Halin graphs: enumerate ordered trees (root >=3 children, other internal nodes >=2 children),
// form Halin graph (leaves joined in preorder cyclic order), find C6-free ones with many leaves.
// Usage: halin N MINLEAVES   -> for trees with exactly N vertices and >= MINLEAVES leaves, report C6-free ones.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 40
int N, MINL;
int cc[MAXN];          // child counts in preorder
int adjm[MAXN][MAXN];
int nb[MAXN][MAXN], dg[MAXN];
long long trees = 0, tested = 0, found = 0;
int bestL = -1;
static int onpath[MAXN];
static int start;
static int dfs6(int v, int depth) {
    // path start..v of length depth (edges); look for cycle of length 6 returning to start
    for (int k = 0; k < dg[v]; k++) {
        int w = nb[v][k];
        if (depth == 5) { if (w == start) return 1; continue; }
        if (w <= start || onpath[w]) continue;
        onpath[w] = 1;
        if (dfs6(w, depth + 1)) { onpath[w] = 0; return 1; }
        onpath[w] = 0;
    }
    return 0;
}
static int hasC6(int n) {
    for (start = 0; start < n; start++) {
        onpath[start] = 1;
        int r = dfs6(start, 0); // depth 0
        onpath[start] = 0;
        if (r) return 1;
    }
    return 0;
}
static void build_and_test(void) {
    int n = N;
    int stack[MAXN], rem[MAXN], sp = 0;
    int par[MAXN];
    int leaves[MAXN], nl = 0;
    for (int i = 0; i < n; i++) dg[i] = 0;
    for (int i = 0; i < n; i++) {
        if (i == 0) par[i] = -1;
        else {
            while (rem[stack[sp - 1]] == 0) sp--;
            par[i] = stack[sp - 1]; rem[par[i]]--;
        }
        if (cc[i] > 0) { stack[sp++] = i; rem[i] = cc[i]; }
        else leaves[nl++] = i;
        if (par[i] >= 0) { int p = par[i]; nb[p][dg[p]++] = i; nb[i][dg[i]++] = p; }
    }
    for (int k = 0; k < nl; k++) {
        int a = leaves[k], b = leaves[(k + 1) % nl];
        nb[a][dg[a]++] = b; nb[b][dg[b]++] = a;
    }
    tested++;
    if (!hasC6(n)) {
        found++;
        if (nl > bestL) bestL = nl;
        if (found <= 20 || nl >= bestL) {
            printf("C6FREE n=%d leaves=%d edges=%d seq=", n, nl, n - 1 + nl);
            for (int i = 0; i < n; i++) printf("%d,", cc[i]);
            printf("\n"); fflush(stdout);
        }
    }
}
// recursive generation of Lukasiewicz sequences
static void gen(int pos, int slots, int leavesSoFar, int consecLeafRun) {
    if (pos == N) { if (slots == 0) { trees++; if (leavesSoFar >= MINL) build_and_test(); } return; }
    if (slots <= 0) return;
    int remainingNodes = N - pos;
    // each remaining slot needs at least one node
    if (slots > remainingNodes) return;
    // upper bound on leaves: current leaves + remaining nodes (crude)
    if (leavesSoFar + remainingNodes < MINL) return;
    // option: leaf
    cc[pos] = 0;
    gen(pos + 1, slots - 1, leavesSoFar + 1, consecLeafRun + 1);
    // option: internal with c children
    int cmin = (pos == 0) ? 3 : 2;
    for (int c = cmin; slots - 1 + c <= remainingNodes - 1 + 0 + 1 && c <= N; c++) {
        cc[pos] = c;
        gen(pos + 1, slots - 1 + c, leavesSoFar, 0);
    }
}
int main(int argc, char **argv) {
    N = atoi(argv[1]); MINL = atoi(argv[2]);
    gen(0, 1, 0, 0);
    fprintf(stderr, "N=%d trees=%lld tested=%lld c6free=%lld bestLeaves=%d\n", N, trees, tested, found, bestL);
    return 0;
}
