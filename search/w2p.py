import sys,math,random
from math import gcd
def isp(n):
    if n<2: return False
    for p in [2,3,5,7,11,13,17,19,23,29,31,37,41]:
        if n%p==0: return n==p
    d,s=n-1,0
    while d%2==0: d//=2;s+=1
    for a in [2,3,5,7,11,13,17,19,23,29,31,37,41]:
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def cnt(ps):
    d=[1]
    for p in ps: d+=[x*p for x in d]
    d.sort(); return sum(gcd(a,b)==1 for a,b in zip(d,d[1:]))
k,target=int(sys.argv[1]),int(sys.argv[2]); w=list(map(int,sys.argv[3:]))
m=min(w)
for lo in [3,4,5,6,7,8,9,10,12,14,16,18,20]:   # log10 of smallest prime
    s=lo*math.log(10)/m
    ps=[]
    for x in w:
        q=int(math.exp(x*s)); q+= (q%2==0)
        while not isp(q): q+=2
        ps.append(q)
    c=cnt(ps)
    if len(set(ps))==k and c>=target: print(c,sorted(ps)); break
    else: print('scale',lo,'->',c,file=sys.stderr)
