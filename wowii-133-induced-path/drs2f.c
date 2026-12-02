// Deficiency-repair search (DRS), version 2 (fail-first, optional anchors).
// Class: connected C4-free graphs with no induced path on PMAX+1 vertices [anchored mode: that contain an induced copy of
// one of the anchor graphs].  Statement to prove: suma(G) := sum_v alpha(G[N(v)]) = 2m-3T <= K*n for every graph of the class.
// A minimum counterexample G satisfies: rho_G(W) >= K|W|+1 for every nonempty proper W such that G-W is again in the class
// (unanchored: every proper W;  anchored: G-W connected and containing an induced anchor), where
// rho_G(W) = 2*#(edges meeting W) - 3*#(triangles meeting W) = suma(G)-suma(G-W).
// State H = induced subgraph of G.  If W is admissible in H (unanchored: W proper subset; anchored: H-W connected and contains an
// induced anchor) and rho_H(W) <= K|W|, then some vertex of W has a neighbour of G outside H.  Fallback W=V(H) (valid when suma(H)<=K n).
// For every state: among admissible deficient singletons choose the one with fewest children (0 children => state is dead);
// if there is none, first admissible deficient W with 2<=|W|<=WMAX, else W=V(H).
// Output: all children H+z (graph6, not canonical).  stderr: summary; lines "CEX ..." for states with suma >= K n+1.
// usage: drs2 PMAX K WMAX [anchor_g6 ...]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
#define MAXN 64
int n; u64 adj[MAXN]; int PMAX,K,WMAX;
int nanch; int an[8]; u64 aadj[8][MAXN];
// ---- induced path through z (vertex index zz) with >= target vertices in graph on nn vertices
static int target,found;
static void armL(int last,u64 used,u64 forb,int len){ // extend second arm; forb = vertices adjacent to path vertices other than last
    if(len>=target){found=1;return;}
    u64 cand=adj[last]&~used&~forb; u64 nf=forb|adj[last];
    while(cand&&!found){int w=__builtin_ctzll(cand);cand&=cand-1; armL(w,used|(1ULL<<w),nf,len+1);} }
static void armR(int zz,int last,u64 used,u64 forb,u64 nbR,int len){
    // path so far: zz ... last (first arm). forb: adjacent to path vertices other than last. nbR: union of adj of first-arm vertices excluding zz
    if(len>=target){found=1;return;}
    // start second arm from zz: candidates adjacent to zz, not used, not adjacent to any first-arm vertex (nbR)
    if(last!=zz){ armL(zz,used,nbR,len); if(found)return; }
    u64 cand=adj[last]&~used&~forb; u64 nf=forb|adj[last];
    while(cand&&!found){int w=__builtin_ctzll(cand);cand&=cand-1; armR(zz,w,used|(1ULL<<w),nf,nbR|adj[w],len+1);} }
static int has_ipath_through(int zz,int k){ target=k;found=0; armR(zz,zz,1ULL<<zz,0,0,1); return found; }
// ---- rho
int ne,nt; u64 em[4096],tm[8192];
static int rho(u64 W){ int e=0,t=0; for(int i=0;i<ne;i++)if(em[i]&W)e++; for(int i=0;i<nt;i++)if(tm[i]&W)t++; return 2*e-3*t; }
// ---- connectivity of H restricted to mask
static int connected(u64 mask){ if(!mask)return 0; u64 seen=mask&-mask,fr=seen; while(fr){int v=__builtin_ctzll(fr);fr&=fr-1;u64 nw=adj[v]&mask&~seen;seen|=nw;fr|=nw;} return seen==mask; }
// ---- induced copy of anchor a inside mask
static int amap[MAXN];
static int emb(int a,int i,u64 mask,u64 used){ if(i==an[a])return 1;
    u64 cand=mask&~used;
    for(int j=0;j<i;j++){ if(aadj[a][i]>>j&1) cand&=adj[amap[j]]; else cand&=~adj[amap[j]]; }
    while(cand){int v=__builtin_ctzll(cand);cand&=cand-1; amap[i]=v; if(emb(a,i+1,mask,used|(1ULL<<v)))return 1;} return 0; }
static int has_anchor(u64 mask){ if(!nanch)return 1; for(int a=0;a<nanch;a++) if(__builtin_popcountll(mask)>=an[a] && emb(a,0,mask,0))return 1; return 0; }
static int admissible(u64 W,u64 full){ if(W==full)return 1; if(!nanch)return 1; u64 rest=full&~W; return connected(rest)&&has_anchor(rest); }
// ---- children
static u64 childS[200000]; static long nch; static u64 Wsel; static int overflow=0; static long limitc=-1; static int aborted=0;
static void genS1(int v,u64 S,u64 nbS,u64 banned){
    if(aborted)return;
    if(v==n){
        for(u64 m=S;m;m&=m-1){int i=__builtin_ctzll(m); adj[i]|=1ULL<<n;} adj[n]=S;
        int bad=has_ipath_through(n,PMAX+1);
        for(u64 m=S;m;m&=m-1){int i=__builtin_ctzll(m); adj[i]&=~(1ULL<<n);} adj[n]=0;
        if(!bad){ if(nch<200000)childS[nch]=S; else overflow=1; nch++; if(limitc>=0&&nch>=limitc)aborted=1; }
        return; }
    if((banned>>v)&1){ genS1(v+1,S,nbS,banned); return; }
    genS1(v+1,S,nbS,banned);
    if(!(adj[v]&nbS)) genS1(v+1,S|(1ULL<<v),nbS|adj[v],banned);
}
// all C4-compatible S meeting Wsel: split by the smallest element w of S∩Wsel
static void genS(int v,u64 S,u64 nbS){ (void)v;(void)S;(void)nbS;
    u64 earlier=0;
    for(u64 m=Wsel;m;m&=m-1){ int w=__builtin_ctzll(m);
        genS1(0,1ULL<<w,adj[w],earlier|(1ULL<<w));
        earlier|=1ULL<<w; }
}
static void out(u64 S){ int nn=n+1; char buf[1024];int k=0; buf[k++]=63+nn; int bit=0,cur=0;
    for(int j=1;j<nn;j++)for(int i=0;i<j;i++){ int b=(j==n)?(int)((S>>i)&1):(int)((adj[i]>>j)&1); cur=(cur<<1)|b;bit++;if(bit==6){buf[k++]=63+cur;bit=0;cur=0;}}
    if(bit){cur<<=(6-bit);buf[k++]=63+cur;} buf[k]=0; puts(buf); }
static int parse(const char*line,u64*A){ int nn=line[0]-63; for(int i=0;i<nn;i++)A[i]=0; int idx=0;
    for(int j=1;j<nn;j++)for(int i=0;i<j;i++){int byte=1+idx/6,bit=5-idx%6; if(((line[byte]-63)>>bit)&1){A[i]|=1ULL<<j;A[j]|=1ULL<<i;} idx++;} return nn; }
int main(int argc,char**argv){ PMAX=atoi(argv[1]); K=atoi(argv[2]); WMAX=atoi(argv[3]); nanch=argc-4; for(int a=0;a<nanch;a++)an[a]=parse(argv[4+a],aadj[a]);
    static char line[2048]; long states=0,dead=0,cex=0,eq=0,fb=0,multi=0; FILE*cert=getenv("DRS_CERT")?fopen(getenv("DRS_CERT"),"a"):NULL; u64 bestW=0;
    static u64 bestS[200000];
    while(fgets(line,sizeof line,stdin)){ n=parse(line,adj); states++; line[strcspn(line,"\n")]=0;
        if(n>=62){fprintf(stderr,"TOO BIG\n");return 1;}
        ne=nt=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(adj[i]>>j&1){ em[ne++]=(1ULL<<i)|(1ULL<<j); for(int k=j+1;k<n;k++)if((adj[i]>>k&1)&&(adj[j]>>k&1)) tm[nt++]=(1ULL<<i)|(1ULL<<j)|(1ULL<<k); }
        u64 full=(n==64)?~0ULL:((1ULL<<n)-1); int suma=2*ne-3*nt;
        if(suma>=K*n+1){ fprintf(stderr,"CEX %s suma=%d n=%d\n",line,suma,n); cex++; }
        if(suma==K*n){ fprintf(stderr,"EQ %s suma=%d n=%d\n",line,suma,n); eq++; }
        long bestc=-1; int have=0;
        // singletons
        for(int w=0;w<n;w++){ u64 W=1ULL<<w; if(n==1)break; if(rho(W)>K)continue; if(!admissible(W,full))continue;
            Wsel=W; nch=0; aborted=0; limitc=bestc; genS(0,0,0); have=1; limitc=-1;
            if(aborted){aborted=0;continue;}
            if(bestc<0||nch<bestc){ bestc=nch; bestW=W; memcpy(bestS,childS,sizeof(u64)*(nch<200000?nch:200000)); }
            if(bestc==0)break; }
        if(!have){ // larger sets
            u64 Wf=0;
            for(int sz=2;sz<=WMAX&&sz<n&&!Wf;sz++){ u64 W=(1ULL<<sz)-1;
                while(W<=full){ if(rho(W)<=K*sz && admissible(W,full)){Wf=W;break;} u64 c=W&-W,r=W+c; W=(((r^W)>>2)/c)|r; } }
            if(Wf)multi++; else {Wf=full;fb++;}
            Wsel=Wf; bestW=Wf; nch=0; genS(0,0,0); bestc=nch; memcpy(bestS,childS,sizeof(u64)*(nch<200000?nch:200000)); }
        if(overflow){fprintf(stderr,"OVERFLOW\n");return 1;}
        if(bestc==0)dead++; if(cert)fprintf(cert,"%s %llx %ld\n",line,(unsigned long long)bestW,bestc);
        for(long i=0;i<bestc;i++)out(bestS[i]);
    }
    fprintf(stderr,"states=%ld dead=%ld cex=%ld eq=%ld multiW=%ld fallbackV=%ld\n",states,dead,cex,eq,multi,fb);
    return 0; }
