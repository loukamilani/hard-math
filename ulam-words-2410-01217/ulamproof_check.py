from ulam import W
from math import comb
# (1) two-run formula
assert all(W(x,y,0)==(comb(x+y-2,x-1)%2==1) for x in range(1,70) for y in range(1,70))
assert all(W(0,x,y)==(comb(x+y-2,x-1)%2==1) for x in range(1,70) for y in range(1,70))
assert all(W(m,0,0)==(m==1) for m in range(1,100))
print('two-run and one-run formulas OK')
# (2) lemma on m
def m(a0,b0,k):
    C=1<<k
    return sum(1 for i in range(0,C-1) if (a0&i)==0 and ((C-2-i)&b0)==0)
def msum(a0,b0,k):
    pc=lambda z: bin(z).count('1'); tot=0
    for nu in range(k):
        if a0%(1<<nu) or b0%(1<<nu): continue
        ah,bh=a0>>(nu+1),b0>>(nu+1)
        if ah&bh: continue
        tot+=2**((k-nu-1)-pc(ah)-pc(bh))
    return tot
for k in range(1,11):
    C=1<<k
    for a0 in range(C):
        for b0 in range(C):
            mm=m(a0,b0,k)
            assert mm==msum(a0,b0,k)
            lhs=(mm==1 and (a0+b0)%C!=0); rhs=(a0+b0==C-1)
            assert lhs==rhs,(k,a0,b0)
print('lemma OK for k<=10')
# (3) count formula: cnt(a,C,b) = 2[a+b = 2 mod C] + m(alpha0,beta0) vs direct count of valid splits
from ulam import V, norm
def cnt_direct(x,y,z):
    N=x+y+z;c=0
    for p in range(1,N):
        if p<=x: pre=(p,0,0)
        elif p<=x+y: pre=(x,p-x,0)
        else: pre=(x,y,p-x-y)
        if p<x: suf=(x-p,y,z)
        elif p<x+y: suf=(0,x+y-p,z)
        else: suf=(N-p,0,0)
        pre=norm(*pre); suf=norm(*suf)
        if pre!=suf and V(*pre) and V(*suf): c+=1
    return c
for k in range(1,6):
    C=1<<k
    for a in range(1,40):
        for b in range(1,40):
            assert cnt_direct(a,C,b)==2*((a+b-2)%C==0)+m((a-1)%C,(b-1)%C,k),(k,a,b)
print('count formula OK')
