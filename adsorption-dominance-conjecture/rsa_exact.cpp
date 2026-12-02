// Exact comparison of the sequential (random sequential adsorption) and static (uniform maximal
// independent set) occupancy laws on graphs read as graph6 from stdin (n <= 20).
// Sequential law in exact integers: T(S)[k] = number of orderings of the available set S whose greedy
// run occupies k vertices;  T(S)[k] = sum over v in S of T(S \ N[v])[k-1] * (|S|-1)! / |S \ N[v]|!.
// Static law: number of maximal independent sets of each size.
// The sequential model dominates iff  cumMIS(k) * n! >= cumT(k) * totalMIS  for every k.
#include <cstdio>
#include <cstring>
#include <cstdint>
#include <unordered_map>
#include <array>
#include <vector>
typedef unsigned __int128 u128; typedef uint64_t u64;
static int n; static uint32_t nb[20], cl[20]; static u64 fact[21];
typedef std::array<u64,21> Dist;
static std::unordered_map<uint32_t,Dist> memo;
static const Dist& T(uint32_t S){
    auto it=memo.find(S); if(it!=memo.end()) return it->second;
    Dist d; d.fill(0);
    if(S==0) d[0]=1;
    else { int s=__builtin_popcount(S);
        for(uint32_t R=S;R;R&=R-1){ int v=__builtin_ctz(R); uint32_t S2=S&~cl[v]; int s2=__builtin_popcount(S2);
            const Dist& e=T(S2); u64 mult=fact[s-1]/fact[s2];
            for(int k=0;k<n;k++) d[k+1]+=e[k]*mult; } }
    return memo.emplace(S,d).first->second;
}
static u64 mis[21];
static void enumMIS(uint32_t P, uint32_t X, int sz){   // P: undecided candidates, X: excluded but not yet dominated
    if(!P){ if(!X) mis[sz]++; return; }
    int v=__builtin_ctz(P);
    enumMIS(P&~cl[v], X&~cl[v], sz+1);                  // v in the set
    enumMIS(P&~(1u<<v), X|(1u<<v), sz);                 // v not in the set: must be dominated later
}
int main(){
    fact[0]=1; for(int i=1;i<=20;i++) fact[i]=fact[i-1]*i;
    char line[256]; long cnt=0, viol=0, statdom=0, equal=0, incomparable=0;
    while(fgets(line,sizeof line,stdin)){
        const unsigned char*p=(const unsigned char*)line; n=p[0]-63; p++; if(n<1||n>20) continue;
        memset(nb,0,sizeof nb); int bits=0,val=0;
        for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(!bits){val=(*p++)-63;bits=6;} bits--; if((val>>bits)&1){nb[i]|=1u<<j; nb[j]|=1u<<i;} }
        for(int i=0;i<n;i++) cl[i]=nb[i]|(1u<<i);
        memo.clear(); Dist seq=T((n==32)?~0u:((1u<<n)-1));
        memset(mis,0,sizeof mis); enumMIS((1u<<n)-1,0,0);
        u64 tot=0; for(int k=0;k<=n;k++) tot+=mis[k];
        u64 cm=0, ct=0; bool below=false, above=false;
        for(int k=0;k<=n;k++){ cm+=mis[k]; ct+=seq[k];
            u128 a=(u128)cm*fact[n], b=(u128)ct*tot;       // P(stat<=k) vs P(seq<=k)
            if(a<b) below=true; if(a>b) above=true; }
        cnt++;
        if(below){ viol++; line[strcspn(line,"\r\n")]=0; printf("VIOLATION %s%s\n",line, above?" (laws incomparable)":" (static model dominates)"); if(above) incomparable++; else statdom++; }
        else if(!above) equal++;
    }
    printf("graphs %ld  violations %ld (static dominates %ld, incomparable %ld)  equal laws %ld\n",cnt,viol,statdom,incomparable,equal);
}
