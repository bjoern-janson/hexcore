import json,sys,hashlib,zipfile
from collections import Counter
def raw(path):
    with zipfile.ZipFile(path) as a:
        return json.loads(a.read(next(n for n in a.namelist() if n.endswith('/raw.json'))))
if len(sys.argv)==3:
    p,q=sys.argv[1:]
else:
    p='../experiments/2476-native-development-service-export-multi-axis-compatible-worlds/evidence.zip'
    q='../experiments/2480-native-development-service-export-dormant-carrier-semantic/evidence.zip'
R,_=raw(p)
F,_,phys=raw(q)
assert ([3,1,4,'relay',0,5],2) in [(k,m) for k,m in phys]
tab={tuple(k):v for k,v,_ in R}
def pick(Q):return sorted(Q,key=lambda k:hashlib.sha256(str(list(k)).encode()).hexdigest())[:64]
ret=Counter();retrows=[]
for k in pick([k for k in tab if k[0]>=2 and k[1]<8 and k[2:]==(0,1,0)]):
    W,m,lag,f,tie=k
    added=(W,m|8,lag,f,tie)
    before,pair,upper=tab[k];after,pair2,upper2=tab[added]
    assert upper==upper2
    fair=tab.get((W+1,m|8,lag,f,tie))
    fair=None if fair is None else fair[0]
    ret['cases']+=1
    ret['gained']+=not before and after
    ret['lost']+=before and not after
    ret['same_pass']+=before and after
    ret['same_fail']+=not before and not after
    ret['loss_restored_by_paid_work']+=before and not after and fair is True
    ret['changed_not_visible_to_oracle']+=(before!=after) and upper
    retrows.append([k,before,after,upper,fair])
Q={tuple(k):v for k,v in F};fore=Counter();forows=[]
for k in pick([k for k in Q if k[2]==1 and k[3] in (2,3) and k[4]==0]):
    size,exact,pair,*_=Q[k]
    rawok=size<=2 and exact<999;rel=exact<=2
    fore['cases']+=1
    fore['both']+=rawok and rel
    fore['relation_only']+=rel and not rawok
    fore['neither']+=not rel and not rawok
    fore['graph_understates']+=pair<exact
    fore['graph_false_capacity_approval']+=pair<=2<exact
    forows.append([k,size,exact,pair,rawok,rel])
assert ret['cases']==fore['cases']==64
print(json.dumps([ret,fore,retrows,forows],sort_keys=True,indent=2))
