// For all words w over alphabet k of length n (w_1 = 0, canonical first-occurrence order), compute
// best occ among subwords with |u|<=h (h=ceil(n/2)) and among |u|>h. Report words where long strictly wins.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
int n,k,h; int w[64]; u64 bestS,bestL;
void dfs(u64*f,int len){ // f[0..n]: f[j]=#occ of u in w[1..j]
  u64 tot=f[n]; if(len<=h){ if(tot>bestS) bestS=tot; } else { if(tot>bestL) bestL=tot; }
  u64 g[64];
  for(int a=0;a<k;a++){ g[0]=0; for(int j=1;j<=n;j++) g[j]=g[j-1]+(w[j]==a?f[j-1]:0); if(g[n]==0) continue; dfs(g,len+1); }
}
int main(int argc,char**argv){ n=atoi(argv[1]); k=atoi(argv[2]); h=(n+1)/2; long long cnt=0,bad=0; u64 worst=0;
  // enumerate words in restricted-growth form (letters appear in order of first occurrence)
  int a[64]; for(int i=0;i<n;i++) a[i]=0;
  while(1){ // check canonical: a[0]=0, a[i]<=max(a[0..i-1])+1
    int ok=1,mx=-1; for(int i=0;i<n;i++){ if(a[i]>mx+1){ok=0;break;} if(a[i]>mx) mx=a[i]; }
    if(ok){ for(int i=0;i<n;i++) w[i+1]=a[i]; u64 f[64]; for(int j=0;j<=n;j++) f[j]=1; bestS=0; bestL=0; dfs(f,0); cnt++;
      if(bestL>bestS){ bad++; if(bad<=10){ printf("COUNTEREX n=%d: ",n); for(int i=0;i<n;i++) printf("%d",a[i]); printf(" short=%llu long=%llu\n",bestS,bestL);} } }
    int i=n-1; while(i>=0 && a[i]==k-1){ a[i]=0; i--; } if(i<0) break; a[i]++; }
  printf("n=%d k=%d words=%lld counterexamples=%lld\n",n,k,cnt,bad); }
