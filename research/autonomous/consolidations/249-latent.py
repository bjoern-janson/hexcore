import json,sys,hashlib,zipfile
from collections import Counter
def raw(path):
    with zipfile.ZipFile(path) as a:
        return json.loads(a.read(next(n for n in a.namelist() if n.endswith('/raw.json'))))
if len(sys.argv)==3:
    p,q=sys.argv[1:]
else:
    p='../experiments/2488-native-development-service-export-dormant-spring-handoff/evidence.zip'
    q='../experiments/2490-native-development-service-export-dormant-joint-regenerative-reserve/evidence.zip'
R,_=raw(p)
F,_=raw(q)
tab={tuple(k):v for k,v in R}
def pick(Q):return sorted(Q,key=lambda k:hashlib.sha256(str(list(k)).encode()).hexdigest())[:64]
ret=Counter();retrows=[]
for k in pick([k for k in tab if k[0] in (3,4) and k[2]>=1 and k[-3:]==(1,0,0)]):
    modified=k[:-2]+(1,0)
    before,after=tab[k][0]==8,tab[modified][0]==8
    ret['cases']+=1
    ret['gained']+=not before and after
    ret['lost']+=before and not after
    ret['same_pass']+=before and after
    ret['same_fail']+=not before and not after
    retrows.append([k,before,after,tab[k],tab[modified]])
Q={tuple(k):v for k,v,c in F};fore=Counter();forows=[]
B=((1,0,1,0,2),(2,1,2,0,1),(2,0,0,2,1),(3,1,2,1,1),(1,1,0,1,0),(2,0,1,2,2),(3,0,3,1,2),(1,0,0,0,0))
def winding(i):a,b,e,s,h=B[i];return max(0,1+max(0,2-h)-s)
for k in pick([k for k in Q if k[2]>=1 and max(winding(k[0]),winding(k[1]))<=2]):
    r=Q[k]
    shared,local,upper,coupon=[r[n]<=3 for n in (0,2,4,5)]
    fore['cases']+=1
    fore['shared_only']+=shared and not local
    fore['both']+=shared and local
    fore['neither']+=not shared and not local
    fore['local_only']+=local and not shared
    fore['independent_upper_only']+=upper and not shared
    fore['coupon_false']+=coupon and not shared
    forows.append([k,r,shared,local,upper,coupon])
assert ret['cases']==fore['cases']==64
print(json.dumps([ret,fore,retrows,forows],sort_keys=True,indent=2))
