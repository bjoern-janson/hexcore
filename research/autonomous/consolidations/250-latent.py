import json,sys,hashlib,zipfile
from collections import Counter
def raw(path):
    with zipfile.ZipFile(path) as a:
        return json.loads(a.read(next(n for n in a.namelist() if n.endswith('/raw.json'))))
if len(sys.argv)==3:
    p,q=sys.argv[1:]
else:
    p='../experiments/2499-native-development-service-export-dormant-asynchronous-recovery/evidence.zip'
    q='../experiments/2500-native-development-service-export-dormant-coherent-aggregate/evidence.zip'
R,_=raw(p)
F,_=raw(q)
K={tuple(k):(n,v,o) for k,n,v,o in R}
def pick(Q):return sorted(Q,key=lambda k:hashlib.sha256(str(list(k)).encode()).hexdigest())[:64]
ret=Counter();retrows=[]
for k in pick([k for k in K if k[3]>0 and k[-1]==8]):
    n,v,o=K[k];a,b=v[3:5]
    assert a[2]==b[2]
    ret['cases']+=1
    ret['version_unsafe_rows']+=a[1]>0
    ret['stale_direction_unsafe_rows']+=b[1]>0
    ret['rows_with_any_abstain']+=a[2]>0
    ret['total_scope_histories']+=n
    ret['scope_abstentions']+=a[2]
    ret['rows_freeze_violates_real_old_work']+=o>0
    retrows.append([k,n,a,b,o])
fore=Counter();forows=[]
for k,A,v,flags in F:
    if k[2]!=1 or k[4]!=0:continue
    u,atomic,parity,late=[bool(flags[j][4]) for j in (0,5,3,4)]
    fore['cases']+=1
    fore['separate']+=u
    fore['aggregate']+=atomic
    fore['optimistic_paid_parity']+=parity
    fore['physically_later_paid_parity']+=late
    fore['both_fail']+=not u and not atomic
    fore['aggregate_only']+=atomic and not u
    forows.append([k,u,atomic,parity,late,A])
assert ret['cases']==fore['cases']==64
print(json.dumps([ret,fore,retrows,forows],sort_keys=True,indent=2))
