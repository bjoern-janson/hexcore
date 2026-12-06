from itertools import product, permutations
from collections import Counter
import json
D=(-1,0,1)
def formed(h,order):
    p=[0,0];cost=0
    for j in order:
        step=(h[j]>p[j])-(h[j]<p[j])
        while p[j]!=h[j]:
            p[j]+=step;cost+=1
    return tuple(p),cost
def jig(h,order):
    return h,sum(map(abs,h))
C=Counter()
for h,order,sign,e in product(product(D,repeat=2),permutations((0,1)),(-1,1),
                             ('none','cut',(0,-1),(0,1),(1,-1),(1,1))):
    f,c=formed(h,order);j,k=jig(h,order);assert (f,c)==(j,k)
    def trials(P):
        q=list(P)
        if e=='cut': return False,False
        if e!='none':q[e[0]]=e[1]
        old=all(abs(x-y)<=1 for x,y in zip(q,h))
        new=q[0]+sign*q[1]==h[0]+sign*h[1]
        return old,new
    old,new=trials(f); static=trials((0,0)); assert (old,new)==trials(j)
    C['contexts']+=1
    C['old_and_new']+=old and new
    C['static_old_and_new']+=all(static)
    C['formed_only']+=old and new and not all(static)
    C['formed_old_eroded']+=not old and e!='cut'
    C['none_effect_signed_joint']+=e=='none' and old and new
    C['jig_ties']+=1
print(json.dumps(C,sort_keys=True))
