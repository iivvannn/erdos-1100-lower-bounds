import sys,math,random
from math import gcd
exec(open(__file__.replace('w2p2.py','w2p.py')).read().split('k,target=')[0])
k,target=int(sys.argv[1]),int(sys.argv[2]); w=list(map(int,sys.argv[3:])); m=min(w); M=max(w)
best=None
for lo10 in [x/20 for x in range(40,62)]:
    s=lo10*math.log(10)/m
    ps=[]
    for x in w:
        q=int(math.exp(x*s)); q+=(q%2==0)
        while not isp(q): q+=2
        ps.append(q)
    c=cnt(ps)
    print(lo10, c, max(ps)<3.3e24, file=sys.stderr)
    if c>=target and max(ps)<3.3e24 and len(set(ps))==k:
        if best is None or max(ps)<max(best): best=ps
print(sorted(best) if best else None)
