# independent re-check of the radius lemma for G13: all C4-free, P8-free graphs obtained from G13 by adding <=4 vertices
# (each adjacent to at least one earlier vertex) have every vertex within distance 3 of the hub.
import sys, itertools
def parse(s):
    d=[ord(c)-63 for c in s]; n=d[0]; bits=[]
    for x in d[1:]:
        for k in range(5,-1,-1): bits.append((x>>k)&1)
    adj=[set() for _ in range(n)]; idx=0
    for j in range(1,n):
        for i in range(j):
            if bits[idx]: adj[i].add(j); adj[j].add(i)
            idx+=1
    return adj
def c4free(adj):
    n=len(adj)
    return all(len(adj[u]&adj[v])<=1 for u in range(n) for v in range(u+1,n))
def has_ip(adj,k):
    n=len(adj)
    def ext(path):
        if len(path)>=k: return True
        last=path[-1]
        for w in adj[last]:
            if w in path: continue
            if any((w in adj[p]) for p in path[:-1]): continue
            if ext(path+[w]): return True
        return False
    return any(ext([s]) for s in range(n))
def ecc(adj,h):
    dist={h:0}; q=[h]
    for x in q:
        for y in adj[x]:
            if y not in dist: dist[y]=dist[x]+1; q.append(y)
    return max(dist.values())
base=parse('L?a?_`IIQICo{?'); h=12
count=[0]*5; worst=0
def rec(adj,depth):
    global worst
    count[depth]+=1; worst=max(worst,ecc(adj,h))
    if depth==4: return
    n=len(adj)
    for r in range(1,n+1):
        for S in itertools.combinations(range(n),r):
            # C4 compatibility quick test
            if any(adj[u]&adj[v] for u,v in itertools.combinations(S,2)): continue
            nadj=[set(a) for a in adj]+[set(S)]
            for s in S: nadj[s].add(n)
            if not c4free(nadj): continue
            if has_ip(nadj,8): continue
            rec(nadj,depth+1)
rec(base,0)
print('graphs by number of added vertices',count,'max distance from hub over all of them:',worst)
