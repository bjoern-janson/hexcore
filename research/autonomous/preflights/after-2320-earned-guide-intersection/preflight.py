from itertools import product
from collections import Counter
import json
N=((1,0),(0,1),(1,1),(1,-1));C=Counter();w=[]
dot=lambda u,v:sum(a*b for a,b in zip(u,v))
for s,a,b,h,loss in product(product(range(-1,2),repeat=2),N,N,(-1,0,1),(False,True)):
    d=a[0]*b[1]-a[1]*b[0];trans=(-a[1],a[0]);entry=tuple(x+h*y for x,y in zip(s,trans))
    l1=sum(abs(x-y) for x,y in zip(entry,s))
    # Independent ordinary actual pin/slot equations by Cramer's rule.
    coarse=dot(a,s)==dot(a,entry)
    ordinary=False
    if not loss and d:
        e,f=dot(a,s),dot(b,s)
        goal=((e*b[1]-a[1]*f)//d,(a[0]*f-b[0]*e)//d)
        assert goal==s
        ordinary=sum(abs(x-y) for x,y in zip(goal,entry))<=1
    formed=bool(d) and not loss and l1<=1
    assert formed==ordinary
    C['contexts']+=1;C['coarse_old_duty_preserved']+=coarse
    C['fine_joint']+=formed
    C['rank_available_but_no_reach']+=bool(d) and not loss and l1>1
print(json.dumps(C,sort_keys=True))
