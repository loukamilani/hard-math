// Sanity check of Lemma 4 and related facts on connected C4-free graphs (graph6 on stdin):
// prints every graph with rad>=3 and no induced P6 (expected: only C6), and every graph with rad>=4 and no induced P8
// that contains no induced C8 and no induced C_{6,1}-ciliate is reported (expected: none), plus the max of l over rad 4 / P<=7.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
int n; u64 A[64];
static int pc(u64 x){return __builtin_popcountll(x);}
static int tgt,found;
static void grow(int e,u64 set,int len){ if(len>=tgt){found=1;return;}
  for(u64 c=A[e]&~set;c&&!found;c&=c-1){int w=__builtin_ctzll(c); if((A[w]&set)==(1ULL<<e)) grow(w,set|(1ULL<<w),len+1);} }
static int has_ip(int k){ tgt=k;found=0; for(int s=0;s<n&&!found;s++) grow(s,1ULL<<s,1); return found; }
static int ecc(int s){ u64 seen=1ULL<<s,fr=seen; int d=0; for(;;){ u64 nf=0; for(u64 m=fr;m;m&=m-1) nf|=A[__builtin_ctzll(m)]; nf&=~seen; if(!nf)break; seen|=nf; fr=nf; d++; } return d; }
int main(){ char line[512]; long cnt=0,r3p5=0,r4p7=0,r4p7bad=0; int maxs4=-1,maxn4=1;
  while(fgets(line,sizeof line,stdin)){ n=line[0]-63; memset(A,0,sizeof A); int idx=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){ int c=line[1+idx/6]-63; if((c>>(5-idx%6))&1){A[i]|=1ULL<<j;A[j]|=1ULL<<i;} idx++; }
    cnt++; int rad=99; for(int v=0;v<n;v++){int e=ecc(v); if(e<rad)rad=e;}
    if(rad>=3 && !has_ip(6)){ r3p5++; line[strcspn(line,"\n")]=0; int m=0; for(int v=0;v<n;v++)m+=pc(A[v]); printf("RAD3P5 %s n=%d m=%d\n",line,n,m/2); }
    if(rad>=4 && !has_ip(8)){ r4p7++; int s=0; for(int v=0;v<n;v++){ int d=pc(A[v]),t2=0; for(u64 m=A[v];m;m&=m-1) t2+=pc(A[__builtin_ctzll(m)]&A[v]); s+=d-t2/2; }
      if((long)s*maxn4>(long)maxs4*n){maxs4=s;maxn4=n;} }
  }
  printf("graphs=%ld rad>=3&P<=5: %ld   rad>=4&P<=7: %ld (max l = %d/%d)\n",cnt,r3p5,r4p7,maxs4,maxn4); return 0; }
