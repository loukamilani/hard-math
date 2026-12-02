// Independent checker (written from scratch) for "deficiency-repair search" certificates.
// usage: vchk PMAX K FULLPATHCHECK cert.txt [anchor_g6 ...]  > children.g6
// cert line: <graph6 H> <W as hex bitmask> <claimed number of children>
// For every state H it checks:
//   - H connected, C4-free (no two vertices with >=2 common neighbours); if FULLPATHCHECK: H has no induced path on PMAX+1 vertices;
//     with anchors: H contains an induced copy of some anchor.
//   - a(v) = alpha(H[N(v)]) computed by brute force (no use of the matching structure);  suma(H) = sum_v a(v).
//   - if W = V(H): report EXCEPTION unless suma(H) <= K n.
//     else: suma(H) - suma(H-W) <= K|W|  (suma(H-W) recomputed by brute force in H-W); with anchors: H-W connected and contains an anchor.
//   - enumerates by brute force every S subset of V(H) with S meeting W such that H+z (N(z)=S) is C4-free (checked on all pairs)
//     and has no induced path on PMAX+1 vertices containing z; prints every such H+z as graph6 on stdout; compares the count with the claim.
// stderr: summary and any error lines.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
static int n; static u64 A[65];
static int PMAX,K;
static int nan_; static int an[8]; static u64 AA[8][65];
static int parse(const char*s,u64*adj){ int m=s[0]-63; for(int i=0;i<m;i++)adj[i]=0; int idx=0;
  for(int j=1;j<m;j++)for(int i=0;i<j;i++){ int c=s[1+idx/6]-63; int b=(c>>(5-idx%6))&1; if(b){adj[i]|=1ULL<<j;adj[j]|=1ULL<<i;} idx++; } return m; }
static void tog6(int m,u64*adj,char*buf){ int k=0; buf[k++]=63+m; int cur=0,nb=0;
  for(int j=1;j<m;j++)for(int i=0;i<j;i++){ cur=(cur<<1)|(int)((adj[i]>>j)&1); nb++; if(nb==6){buf[k++]=63+cur;cur=0;nb=0;} }
  if(nb){cur<<=(6-nb);buf[k++]=63+cur;} buf[k]=0; }
static int pc(u64 x){ return __builtin_popcountll(x); }
// maximum independent set of the subgraph induced on mask (brute-force branching)
static int mis(u64*adj,u64 mask){ if(!mask)return 0; int v=__builtin_ctzll(mask); u64 rest=mask&~(1ULL<<v);
  int a=mis(adj,rest); int b=1+mis(adj,rest&~adj[v]); return a>b?a:b; }
static int suma_mask(u64*adj,u64 mask){ int s=0; for(int v=0;v<64;v++) if(mask>>v&1){ s+=mis(adj,adj[v]&mask); } return s; }
static int connected_mask(u64*adj,u64 mask){ if(!mask)return 0; u64 seen=mask&(~mask+1), fr=seen;
  while(fr){ u64 nf=0; for(u64 m=fr;m;m&=m-1){ nf|=adj[__builtin_ctzll(m)]; } nf&=mask&~seen; seen|=nf; fr=nf; } return seen==mask; }
static int c4free(int m,u64*adj){ for(int u=0;u<m;u++)for(int v=u+1;v<m;v++) if(pc(adj[u]&adj[v])>1) return 0; return 1; }
// induced path search: path stored in array; a new vertex w appended at end e must satisfy N(w) & pathset == {e}
static int tgt; static int found;
static u64 *G;
static void growB(int e,u64 set,int len){ // second phase: extend at end e only
  if(len>=tgt){found=1;return;}
  for(u64 c=G[e]&~set;c&&!found;c&=c-1){ int w=__builtin_ctzll(c); if((G[w]&set)==(1ULL<<e)) growB(w,set|(1ULL<<w),len+1); } }
static void growA(int z,int e,u64 set,int len){ // first phase: extend at end e; at each node also try phase 2 from z
  if(len>=tgt){found=1;return;}
  if(e!=z){ growB(z,set,len); if(found)return; }
  for(u64 c=G[e]&~set;c&&!found;c&=c-1){ int w=__builtin_ctzll(c); if((G[w]&set)==(1ULL<<e)) growA(z,w,set|(1ULL<<w),len+1); } }
static int ipath_through(u64*adj,int z,int k){ G=adj; tgt=k; found=0; growA(z,z,1ULL<<z,1); return found; }
static void growF(int e,u64 set,int len){ if(len>=tgt){found=1;return;}
  for(u64 c=G[e]&~set;c&&!found;c&=c-1){ int w=__builtin_ctzll(c); if((G[w]&set)==(1ULL<<e)) growF(w,set|(1ULL<<w),len+1); } }
static int ipath_any(u64*adj,int m,int k){ G=adj; tgt=k; found=0; for(int s=0;s<m&&!found;s++) growF(s,1ULL<<s,1); return found; }
// induced copy of anchor a inside mask
static int mp[64];
static int emb(int a,int i,u64*adj,u64 mask,u64 used){ if(i==an[a])return 1;
  for(int v=0;v<64;v++){ if(!(mask>>v&1)||(used>>v&1))continue; int ok=1;
    for(int j=0;j<i&&ok;j++){ int ea=(AA[a][i]>>j)&1, eh=(adj[v]>>mp[j])&1; if(ea!=eh)ok=0; }
    if(!ok)continue; mp[i]=v; if(emb(a,i+1,adj,mask,used|(1ULL<<v)))return 1; } return 0; }
static int has_anchor(u64*adj,u64 mask){ if(!nan_)return 1; for(int a=0;a<nan_;a++) if(pc(mask)>=an[a]&&emb(a,0,adj,mask,0))return 1; return 0; }
// children enumeration
static u64 W; static long cnt; static u64 B[65]; static int ord_[64];
// vertices are visited in the order ord_[0..n-1], with the vertices of W first; once all W-vertices are passed with S∩W empty, prune.
static void rec(int i,u64 S){
  if(i>=pc(W) && !(S&W)) return;
  if(i==n){
    for(int j=0;j<n;j++) B[j]=A[j]|((S>>j&1)?(1ULL<<n):0); B[n]=S;
    if(!c4free(n+1,B))return;
    if(ipath_through(B,n,PMAX+1))return;
    char buf[2048]; tog6(n+1,B,buf); puts(buf); cnt++; return; }
  int v=ord_[i];
  rec(i+1,S);
  // prune: adding v must not create two common neighbours with z: v and any s in S must not share a neighbour in H
  for(u64 m=S;m;m&=m-1){ int s=__builtin_ctzll(m); if(A[v]&A[s]) return; }
  rec(i+1,S|(1ULL<<v));
}
int main(int argc,char**argv){
  PMAX=atoi(argv[1]); K=atoi(argv[2]); int full=atoi(argv[3]); FILE*f=fopen(argv[4],"r"); if(!f){perror("cert");return 2;}
  nan_=argc-5; for(int a=0;a<nan_;a++) an[a]=parse(argv[5+a],AA[a]);
  char line[4096]; long st=0,err=0,exc=0,mism=0,totch=0;
  while(fgets(line,sizeof line,f)){
    char g[2048]; char wh[64]; long claim;
    if(sscanf(line,"%s %s %ld",g,wh,&claim)!=3){fprintf(stderr,"BADLINE %s",line);err++;continue;}
    n=parse(g,A); W=strtoull(wh,NULL,16); st++;
    u64 fullm=(n==64)?~0ULL:((1ULL<<n)-1);
    if(n>=63){fprintf(stderr,"TOO BIG %s\n",g);err++;continue;}
    if(!connected_mask(A,fullm)){fprintf(stderr,"NOTCONN %s\n",g);err++;}
    if(!c4free(n,A)){fprintf(stderr,"NOTC4FREE %s\n",g);err++;}
    if(full && ipath_any(A,n,PMAX+1)){fprintf(stderr,"LONGPATH %s\n",g);err++;}
    if(!has_anchor(A,fullm)){fprintf(stderr,"NOANCHOR %s\n",g);err++;}
    if(W==0||(W&~fullm)){fprintf(stderr,"BADW %s\n",g);err++;continue;}
    int s=suma_mask(A,fullm);
    if(W==fullm){ if(s>K*n){fprintf(stderr,"EXCEPTION %s suma=%d n=%d\n",g,s,n);exc++;} }
    else { int s2=suma_mask(A,fullm&~W); int rho=s-s2; if(rho>K*pc(W)){fprintf(stderr,"NOTDEFICIENT %s rho=%d |W|=%d\n",g,rho,pc(W));err++;}
      if(nan_){ u64 rest=fullm&~W; if(!connected_mask(A,rest)||!has_anchor(A,rest)){fprintf(stderr,"NOTADMISSIBLE %s\n",g);err++;} }
      if(s>K*n){fprintf(stderr,"EXCEPTION(nonfull W) %s suma=%d n=%d\n",g,s,n);exc++;} }
    { int k=0; for(int v=0;v<n;v++) if(W>>v&1) ord_[k++]=v; for(int v=0;v<n;v++) if(!(W>>v&1)) ord_[k++]=v; } cnt=0; rec(0,0); totch+=cnt; if(cnt!=claim){fprintf(stderr,"COUNTMISMATCH %s %ld %ld\n",g,cnt,claim);mism++;}
  }
  fprintf(stderr,"SUMMARY states=%ld errors=%ld exceptions=%ld countmismatch=%ld children=%ld\n",st,err,exc,mism,totch);
  return 0; }
