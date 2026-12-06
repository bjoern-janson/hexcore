"""One fixed-budget retrospective graph pass against 16 prospective verdicts."""
import io,json,sys,zipfile,types,tempfile
from pathlib import Path
here=Path(__file__).resolve().parent
loc=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'experiments'
def descriptor(prefix):
    candidates=list(loc.glob(prefix+'-*/evidence.zip'))
    assert len(candidates)==1
    return zipfile.ZipFile(candidates[0])
def load(z,f):
    return z.read(next(x for x in z.namelist() if x.endswith('/'+f)))
old=descriptor('2578'); forward=descriptor('2580')
R=json.loads(load(old,'raw.json'));site,rows=R
_,_,key,H,E,d,B=next(x for x in json.loads(load(old,'plants.json')) if x[0]==site)
H=tuple(H)+(9,); E=tuple(map(tuple,E))+((9,10),(6,10),(7,9))
a=key[4]
lib=types.ModuleType('original2578')
exec(compile(load(old,'experiment.py'),'original2578-experiment','exec'),lib.__dict__)
solve=lib.factory(E,H,d,B,a,-1,'local',0)
u=solve.__wrapped__
moves=dict(zip(u.__code__.co_freevars,(v.cell_contents for v in u.__closure__)))['movements']
P=next(q for l,w,m,q,*_ in rows if (l,w,m)==(0,0,'local'))
named=H[-2],H[-1]
first=next(r for r in P if r[:4]==[8713,-1,1,5])
second=min(r for r in P if r[1:4]==[0,0,4])
def inspect(path):
    # Independent by-site reconstruction of physical stocks, mismatched portal phases and milestones.
    initial=path[0];prev=initial
    for t,state in enumerate(path[1:],1):
        ps,bits,sa,sb,qi,vi=prev
        ns,out,x,y,q,v=state
        changed=[(i,r,s) for i,(r,s) in enumerate(zip(ps,ns)) if r!=s]
        used=set();phase=[sa,sb]
        assert changed
        for i,r,s in changed:
            z=E.index(tuple(sorted((r,s))))
            R={0 if c<6 else 1 if c<9 else 2 for c in (r,s)}
            assert not (R&used)
            used|=R
            assert ps.count(s)<1+int(bool(B&(1<<s)))
            if z>=len(E)-2:
                p=z-len(E)+2;sign=1 if s>=9 else -1
                assert phase[p]!=sign
                phase[p]=0 if phase[p] else sign
                if i==len(H)-2 and z==len(E)-2 and r==6 and s==10:vi|=2
            else:
                assert bool(bits&(1<<z))==(r>s)
                bits^=1<<z
            if i==len(H)-1 and s==6:vi|=4
            if t<=6:qi|=int((i,s)==(2,a))|(2*int((i,s)==(len(H)-2,8)))|(4*int((i,s)==(len(H)-1,10)))
        assert (bits,*phase,qi,vi)==(out,x,y,q,v)
        prev=state
def retrospective(row):
    d,x,y,times=row[0],row[1],row[2],row[4]
    init=(H,d,x,y,0,0);current=[init];parents={init:None};cost=0;closed=0;wins=[None,None];stop=False
    for t in range(1,13):
        nxt=[]
        for z in current:
            pp,g,i,j,q,seen=z
            for pp2,g2,i2,j2,duty,v in moves(pp,g,i,j):
                if cost==25000:stop=True;break
                cost+=1
                old=q|duty if t<=6 else q
                if t>=6 and old!=7:continue
                q2=(pp2,g2,i2,j2,old,seen|v)
                if q2 in parents:continue
                parents[q2]=z;nxt.append(q2)
                if pp2==H and g2==d and old==7 and (seen|v)==6:
                    for k in (0,1):
                        if wins[k] is None and (not k or not(i2 or j2)):
                            path=[q2]
                            while parents[path[-1]] is not None:path.append(parents[path[-1]])
                            path=path[::-1];inspect(path);wins[k]=[t,path]
            if stop:break
        if stop:break
        closed=t;current=nxt
        if not current:closed=12;break
    frozen=[]
    for D in range(5,13):
        def verdict(w):
            return True if w is not None and w[0]<=D else False if closed>=D else None
        frozen.append([D,all(v<=D for v in times[0]),verdict(wins[0]),verdict(wins[1])])
    return dict(start=row[:4],closed=closed,inspected=cost,atoms=frozen,witnesses=wins)
def main():
    R=json.loads(load(forward,'raw.json'))
    all_comps=sorted((s['deadline'],s['hold'],w[0],w[1],s['oracle'][i],s['modes']['sample2'][1][i]['joint'],s['modes']['atomic'][1][i]['joint']) for s in R for i,w in enumerate(s['worlds']))
    print(json.dumps({'retrospective':[retrospective(row) for row in (first,second)],'forward_atoms':all_comps[:16],
                      'forward_path':'Use verified existing prospective verdicts; complete cohort search executed once in the frozen 2580 primary. Matched tranche reconstructs 16 contract judgements without second search.'},
                     separators=(',',':'),sort_keys=True))
if __name__=='__main__':main()
