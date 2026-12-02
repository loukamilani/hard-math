// Independent check of the Bryant-Christensen conjectures (A344018): T(k-c,k) = number of cycles of
// length k in the binary de Bruijn graph of order n = k-c = number of primitive binary necklaces of
// length k whose k cyclic windows of length n are pairwise distinct.
// Method A (brute force, k <= 24): enumerate necklace representatives directly.
// Method B (k <= 127): T = L(k) - #bad necklaces, generating every word w having a shift d with
//   E_d = {m : w_m != w_{m+d}} contained in an arc of length c, from (d, E, orbit values),
//   and collecting canonical rotations in a hash set.  (A window collision at i, i+d means
//   E_d is inside the complementary arc of length c.)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
static int K, C;
static int gcd(int a, int b){ while(b){ int t=a%b; a=b; b=t; } return a; }
static u128 rotl(u128 x, int r){ if(!r) return x; u128 mask = (K==128)?~(u128)0:(((u128)1<<K)-1); return ((x<<r)|(x>>(K-r)))&mask; }
static u128 canon(u128 x){ u128 b=x; for(int r=1;r<K;r++){ u128 y=rotl(x,r); if(y<b) b=y; } return b; }
static int primitive(u128 x){ for(int p=1;p<K;p++) if(K%p==0 && rotl(x,p)==x) return 0; return 1; }
static int bit(u128 x, int i){ return (int)((x>>i)&1); }
// window check: all K cyclic windows of length n distinct
static int good(u128 x, int n){
  // direct comparison of the K cyclic windows of length n (no use of E_d)
  unsigned long long win[256];
  for(int i=0;i<K;i++){ unsigned long long v=0; for(int t=0;t<n;t++) v=(v<<1)|bit(x,(i+t)%K); win[i]=v; }
  for(int i=0;i<K;i++) for(int j=i+1;j<K;j++) if(win[i]==win[j]) return 0;
  return 1;
}
// hash set of u128
static u128 *tab; static char *used; static long tsz, tcount;
static void hinit(long sz){ tsz=sz; tab=calloc(sz,sizeof(u128)); used=calloc(sz,1); tcount=0; }
static void hfree(void){ free(tab); free(used); }
static void hins(u128 x){ unsigned long long h=(unsigned long long)(x ^ (x>>64)) * 0x9E3779B97F4A7C15ULL; long i=h%tsz;
  while(used[i]){ if(tab[i]==x) return; i=(i+1)%tsz; } used[i]=1; tab[i]=x; tcount++; if(tcount*2>tsz){ fprintf(stderr,"hash full\n"); exit(1);} }
static double Lk(int k){ // primitive necklaces, exact for k <= 60 via long double; use integer arithmetic below
  return 0; }
static long long mob(int n){ int r=1; for(int p=2;p*p<=n;p++){ if(n%p==0){ n/=p; if(n%p==0) return 0; r=-r; } } if(n>1) r=-r; return r; }
int main(int argc, char**argv){
  C = atoi(argv[1]); int kmin=atoi(argv[2]), kmax=atoi(argv[3]); int brute_max = argc>4 ? atoi(argv[4]) : 0;
  for(K=kmin; K<=kmax; K++){
    int n = K - C;
    // L(k) exactly as 128-bit: (1/k) sum mu(d) 2^(k/d)
    __int128 S=0; for(int d=1; d<=K; d++) if(K%d==0){ long long mu=mob(d); if(mu) S += mu * ((__int128)1 << (K/d)); }
    __int128 L = S / K;
    hinit(1L<<23);
    for(int d=1; d<=K/2; d++){
      int h=gcd(d,K); if(h > C-1) continue;
      for(int lam=0; lam<K; lam++) for(int P=0; P<(1<<C); P++){
        if(!(P&1)) continue;            // 0 in P (leftmost point at lam)
        int par[128]; memset(par,0,sizeof(par));
        for(int t=0;t<C;t++) if(P>>t&1) par[((lam+t)%K)%h]^=1;
        int ok=1; for(int r=0;r<h;r++) if(par[r]) ok=0; if(!ok) continue;
        char inE[128]; memset(inE,0,sizeof(inE)); for(int t=0;t<C;t++) if(P>>t&1) inE[(lam+t)%K]=1;
        for(int base=0; base<(1<<h); base++){
          u128 w=0; char val[128];
          for(int r=0;r<h;r++){ int m=r, v=(base>>r)&1; for(int s=0;s<K/h;s++){ val[m]=v; v ^= inE[m]; m=(m+d)%K; } }
          for(int m=0;m<K;m++) if(val[m]) w |= ((u128)1<<m);
          if(!primitive(w)){ fprintf(stderr,"non-primitive generated?\n"); continue; }
          hins(canon(w));
        }
      }
    }
    long long B = tcount; hfree();
    __int128 T = L - B;
    // conjectured formula
    long long A=0; for(int m=1;m<=K;m++) if(gcd(m,K) <= C-1) A++;
    long long corr = (C==4) ? 10 - 2*gcd(K,2) : (C==5) ? 19 - gcd(K,3) : (C==6) ? 48 - 4*gcd(K,2) - 2*gcd(K,3) : 0;
    __int128 F = L - ((__int128)1<<(C-2))*A + corr;
    long long brute=-1;
    if(K <= brute_max){
      brute=0;
      for(unsigned long long x=0; x < (1ULL<<K); x++){ u128 w=x; if(canon(w)!=w) continue; if(!primitive(w)) continue; if(good(w,n)) brute++; }
    }
    printf("c=%d k=%d n=%d: T=%lld formula=%lld %s", C, K, n, (long long)T, (long long)F, T==F?"EQUAL":"DIFF");
    if(brute>=0) printf("  brute=%lld %s", brute, brute==(long long)T?"(agrees)":"(DISAGREES)");
    printf("\n"); fflush(stdout);
  }
  return 0;
}
