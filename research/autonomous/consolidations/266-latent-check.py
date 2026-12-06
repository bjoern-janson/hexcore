import json,sys
D=json.load(open(sys.argv[1]))
parts={'01':0,'12':1,'14':1,'23':2,'34':2,'24':2}
target=('02431','04132')
def finish(goal,stock,add=''):
    q={('01432','0',stock)}
    for t in range(1,5):
        new=set()
        for p,i,n in q:
            new.add((p,i,n))
            for e in set(parts)|({add} if add else set()):
                if i not in e:continue
                j=e[1-e.index(i)]
                y=list(p);a,b=int(i),int(j);y[a],y[b]=y[b],y[a]
                new.add((''.join(y),j,n))
                for typ in ((parts[e],3) if e in parts else (3,)):
                    if n[typ]:
                        v=list(n);v[typ]-=1;new.add((p,j,tuple(v)))
        if any(s=='0' and p==target[goal] for p,s,_ in new):return 1
        q=new
    return 0
assert len(D['retrospective'])==len(D['prospective'])==8
for z in D['retrospective']:
    g=z['goal'];s=tuple(map(int,z['stock']))
    assert z['typed']==finish(g,s)
    assert z['universal']==finish(g,(0,0,0,3))
for z in D['prospective']:
    g=z['goal']
    assert z['retained']==finish(g,(0,0,0,0),z['edge'])
    assert z['unmounted']==finish(g,(0,0,0,0))
print('Verified 16 archival and 16 prospective verdicts by independent physical edge-word enumeration.')
print('Archived typed/universal:',[sum(x[k] for x in D['retrospective']) for k in ('typed','universal')])
print('Forward retained/unmounted:',[sum(x[k] for x in D['prospective']) for k in ('retained','unmounted')])
