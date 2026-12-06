from itertools import product
from collections import Counter
import json
N=((1,0),(0,1),(1,1),(1,-1));C=Counter()
dot=lambda a,b:sum(u*v for u,v in zip(a,b))
for s,a,b,h,loss in product(product(range(-1,2),repeat=2),N,N,(-1,0,1),(False,True)):
    p=(2*s[0]-2*h*a[1],2*s[1]+2*h*a[0])
    v=tuple(2*x for x in s);m,n=dot(a,v),dot(b,v)
    X=[x for x in product(range(-4,5),repeat=2) if dot(a,x)==m and (loss or dot(b,x)==n)]
    rank=(a[0]*b[1]!=a[1]*b[0]) and not loss
    if rank:assert X==[v]
    yn=rank and any(sum(abs(i-j) for i,j in zip(p,x))<=2 for x in X)
    C['contexts']+=1
    C['coarse_old_duty_preserved']+=dot(a,p)==m
    C['fine_joint']+=yn
    C['rank_available_but_no_reach']+=rank and not yn
assert dict(C)==json.load(open('preflight.json'))
