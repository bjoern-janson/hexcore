"""Finite local checks for Sun arXiv:2610.13971v1; no global side maps."""
from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import product
import json

H=range(16)
ns=(2400,2436)
assert ns[0]==16*(22*5+10*4)
assert 2435**4 < 32**9 < ns[1]**4 and ns[0]**4 < 32**9
def parity(x,y): return (x&y).bit_count()%2
def char(x,y): return 1-2*parity(x,y)
def lin(cols,x):
    val=0
    for i,c in enumerate(cols):
        if x>>i&1: val^=c
    return val
def mask(layer,c):
    if not layer: return ("C1",) if c in (6,7,10,11) else ()
    if c in (6,10): return "A1 B1 B2 C1 P Q R".split()
    if c in (7,11): return "A1 A2 B1 C1 P Q R".split()
    return "A1 A3 B1 B2 C1 P Q R".split()
twist=dict(zip("A1 A2 A3 B1 B2 B3 C1 C2 C3 P Q R".split(),[3,0,0,5,9,0,6,9,0,10,12,15]))
B=((9,4,8,6),(8,6,4,9))
def residual(mask_fn):
    out=[]
    for r,beta in product(H,repeat=2):
        b0,b1=(lin(a,beta) for a in B)
        n=sum(char(twist[m],beta)*char(c,r^lin(B[l],beta))
              for l,c in product(range(2),H) for m in mask_fn(l,c))
        if n!=128*(b0==b1==r):out.append([r,beta,n])
    return out
assert not residual(mask)
drop=residual(lambda l,c:mask(l,c)[:-1] if (l,c)==(1,0) else mask(l,c))
assert [0,0,127] in drop  # Negative control: reject a dropped literal support.
rows=((2,4,8,3),(4,8,3,6),(7,14,15,13))
for s in range(1,8):
    images=set()
    for x in H:
        y=0
        for i,col in enumerate(rows):
            if s>>i&1:y^=lin(col,x)
        images.add(y)
    assert len(images)==16

def cw(q):
    return [(0,9,0),(0,0,9),(9,0,0)]+[a for i in range(1,q+1)
              for a in ((0,i,i),(i,0,i),(i,i,0))]
def combine(dst, tensors, mult=1):
    for (a,x,c),(b,y,d),(z,w,e) in product(*tensors):
        dst[(a+b+z,x,y,w)]+=c*d*e*mult
def keep(T, condition):
    return {k:v for k,v in T.items() if v and condition(k[0])}
def base_rank(q):
    factor=lambda order,l,cinf=0:[(0,0,F(1))]+[(1,i,l) for i in order]+([(2,9,cinf)] if cinf else [])
    orders=tuple(range(1,q+1))
    families=[(F(1),factor([i],F(1))) for i in orders]
    L={2:[(F(1,4),2,4),(F(-9,4),F(2,3),0)],
       3:[(F(1),1,1),(F(-4),F(1,2),0)]}[q]
    families += [(scale,factor(orders,s,c)) for scale,s,c in L]
    dst=defaultdict(F)
    for scale,fac in families:combine(dst,[fac]*3,scale)
    assert keep(dst,lambda d:d<=2)=={(2,*k):1 for k in cw(q)}
    return len(families)

def check_active():
    one=lambda d,x:[(d,x,1)]
    xis={0:one(2,"xe"),1:one(3,"xr1"),2:one(0,"xr2"),3:one(0,"xr3"),9:one(2,"xr1")}
    yis={0:one(-1,"yr0"),1:one(-1,"ybar"),2:one(1,"yr1"),3:one(1,"yr2"),9:[]}
    zis={0:one(-1,"z0"),1:one(-1,"ze"),2:[],3:one(1,"z1"),9:[]}
    raw=defaultdict(F)
    for x,y,z in cw(3):combine(raw,[xis[x],yis[y],zis[z]])
    assert not keep(raw,lambda d:d<0)
    # Columns of the printed X map A, on the raw X basis. Rename Y colors.
    A={"xr1":["x0","x1","x2","x3"],"xr2":["x0","x1"],"xr3":["x0"],"xe":["xe"]}
    out=defaultdict(F)
    for (_,x,y,z),s in keep(raw,lambda d:d==0).items():
        for a in A[x]:out[(0,a,y,z)]+=s
    expected=[(x,"yr0","z0") for x in A["xr1"]]+[(x,"yr1","z0") for x in A["xr2"]]
    expected += [("x0","yr2","z0"),("x0","yr0","z1"),("xe","ybar","ze")]
    assert dict(out)=={(0,*k):1 for k in expected}
    return len(out)
lanes=Counter()
cycles=set()
for q,r,e,d,a in product(H,H,range(2),range(2),range(2)):
    labels=((q,e,a),(r,d,a^e),(q^r,e^d,a^e^d))
    lanes["".join(str(int(l==(0,0,0))) for l in labels)]+=1
    for h in H:
        edges=tuple(((base,c),(base^delta,c^p)) for base,(delta,p,c) in zip((h,h^q,h^q^r),labels))
        assert all(edges[i][1]==edges[(i+1)%3][0] for i in range(3)) and edges not in cycles
        cycles.add(edges)
assert dict(lanes)=={"111":1,"100":31,"010":31,"001":31,"000":1954}
assert len(cycles)==32**3
print(json.dumps(dict(source_bound=ns[0],competing_integer_lower_bound=ns[1],
                      two_chart_cases=256,missing_support_negative_control=len(drop),
                      invertible_row_subsets=7,source_rank_one_counts=[base_rank(2),base_rank(3)],
                      active_Y_leading_monomials=check_active(),zero_defect=dict(lanes),matrix_cycles=len(cycles),
                      scope="local source and target checks only; no source-to-target global coefficient"),sort_keys=True,indent=2))
