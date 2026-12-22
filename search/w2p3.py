import sys,math
from math import gcd, isqrt
from decimal import Decimal, getcontext
getcontext().prec=80
exec(open(__file__.replace('w2p3.py','w2p.py')).read().split('k,target=')[0])
LIM=3317044064679887385961981
def nextp(x):
    x+= (x%2==0)
    while not isp(x): x+=2
    return x
def pock(X):
    q=nextp(2*isqrt(X)+3); assert q<LIM
    t=max(1,(X-1)//(2*q))
    while True:
        p=2*t*q+1
        if pow(2,p-1,p)==1:
            for a in range(2,200):
                if pow(a,p-1,p)!=1: break
                if gcd(pow(a,(p-1)//q,p)-1,p)==1: return p,q,a
        t+=1
k,target=int(sys.argv[1]),int(sys.argv[2]); lo10=float(sys.argv[3]); w=list(map(int,sys.argv[4:])); m=min(w)
s=Decimal(lo10)*Decimal(10).ln()/Decimal(m)
ps=[];cert={}
for x in w:
    X=int((Decimal(x)*s).exp())
    if X<LIM//2: ps.append(nextp(X))
    else:
        p,q,a=pock(X); ps.append(p); cert[str(p)]={"q":str(q),"a":a}
c=cnt(ps); print(c,file=sys.stderr)
import json
if c>=target: print(json.dumps({"k":k,"coprime_pairs":c,"primes":[str(p) for p in sorted(ps)],"pocklington":cert}))
