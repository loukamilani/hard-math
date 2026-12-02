import sys
from functools import lru_cache
sys.setrecursionlimit(100000)
@lru_cache(maxsize=None)
def U(w):  # general: w a string over {0,1}
    if len(w)==1: return True
    c=0
    for p in range(1,len(w)):
        a,b=w[:p],w[p:]
        if a!=b and U(a) and U(b):
            c+=1
            if c>1: return False
    return c==1
def norm(x,y,z):
    if y==0: return (x+z,0,0)
    return (x,y,z)
@lru_cache(maxsize=None)
def V(x,y,z): # word 0^x 1^y 0^z, canonical
    N=x+y+z
    if N==1: return True
    c=0
    for p in range(1,N):
        if p<=x: pre=(p,0,0)
        elif p<=x+y: pre=(x,p-x,0)
        else: pre=(x,y,p-x-y)
        if p<x: suf=(x-p,y,z)
        elif p<x+y: suf=(0,x+y-p,z)
        else: suf=(N-p,0,0)
        pre=norm(*pre); suf=norm(*suf)
        if pre!=suf and V(*pre) and V(*suf):
            c+=1
            if c>1: return False
    return c==1
def W(x,y,z): return V(*norm(x,y,z))
if __name__=='__main__':
    # validate V against U for all 3-run-shape words up to length 18
    bad=0
    for N in range(1,19):
        for x in range(N+1):
            for y in range(N-x+1):
                z=N-x-y
                s='0'*x+'1'*y+'0'*z
                if U(s)!=W(x,y,z): bad+=1
    print('validation mismatches:',bad)
