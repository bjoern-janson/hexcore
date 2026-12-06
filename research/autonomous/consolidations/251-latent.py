import json,sys,hashlib,zipfile
from collections import Counter
def raw(path):
    with zipfile.ZipFile(path) as a:
        return json.loads(a.read(next(n for n in a.namelist() if n.endswith('/raw.json'))))
if len(sys.argv)==3:
    p,q=sys.argv[1:]
else:
    p='../experiments/2508-native-development-service-export-dormant-old-stroke-renewal/evidence.zip'
    q='../experiments/2510-native-development-service-export-dormant-read-renewal-composition/evidence.zip'
R,_=raw(p)
F,_=raw(q)
K={tuple(k):v for k,v in R}
def pick(Q):return sorted(Q,key=lambda k:hashlib.sha256(str(list(k)).encode()).hexdigest())[:64]
ret=Counter();retrows=[]
for k in pick([k for k in K if k[2]>=2 and k[3:]==(1,1)]):
    q=k[:3]+(2,1);a,b,c=K[k][3][0],K[q][3][0],K[q][4][0]
    ret['cases']+=1
    ret['gained']+=not a and b
    ret['lost']+=a and not b
    ret['both']+=a and b
    ret['neither']+=not a and not b
    ret['still_needs_off_route']+=not b and c
    retrows.append([k,q,a,b,c])
fore=Counter();forows=[]
Q={tuple(k):v for k,v in F}
for k in pick([k for k in Q if k[3]>=2 and k[5]>=4]):
    a,b,c,d,e=[p[0] for p in Q[k]]
    fore['cases']+=1
    fore['touch_only']+=b and not a
    fore['both']+=a and b
    fore['neither']+=not a and not b
    fore['gains_need_noncheapest']+=b and not a and not d
    fore['only_detached']+=c and not b
    forows.append([k,a,b,c,d,e])
assert ret['cases']==fore['cases']==64
print(json.dumps([ret,fore,retrows,forows],sort_keys=True,indent=2))
