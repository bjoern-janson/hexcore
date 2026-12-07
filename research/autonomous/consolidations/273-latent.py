import sys,json,hashlib,zipfile
from pathlib import Path
here=Path(__file__).resolve().parent
experiments=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'experiments'
def data(slug):
    with zipfile.ZipFile(experiments/slug/'evidence.zip') as z:
        members=[n for n in z.namelist() if n.endswith('/raw.json')]
        assert len(members)==1
        raw=z.read(members[0])
    return raw,json.loads(raw)
orig,R=data('2729-real-regenerative-handoff')
assert hashlib.sha256(orig).hexdigest()=='aad45389f89c117b1f156dd6c55bd9b42fb2bcd7d5633c4927d075849ac5c075'
later,F=data('2730-retained-work-cavity')
assert hashlib.sha256(later).hexdigest()=='581c2e5ffe8b0666ef4e146085987201eccb2ddcbda4a032bf0152ccf7b2e600'
M={tuple(m):v for m,v in F['timings']}
compare={
  'retrospective':[(h,R['timings']['3'][j][1][:2],R['timings']['5'][j][1][:2]) for j,h in enumerate(F['windows']) if not j%8],
  'forward':[(h,M[(0,1,0,0,0,False,False)][j][:2],M[(0,1,0,1,0,False,False)][j][:2]) for j,h in enumerate(F['windows']) if not j%8],
}
assert all(R['timings'][k][j][0]==h for k in ('3','5') for j,h in enumerate(F['windows']))
summary={}
for a,V in compare.items():
 old=[sum(row[i][0] for row in V) for i in (1,2)]
 pair=[sum(row[i][1].bit_count() for row in V) for i in (1,2)]
 g=sum((z[1]&~y[1]).bit_count() for h,y,z in V)
 l=sum((y[1]&~z[1]).bit_count() for h,y,z in V)
 summary[a]={'old':old,'paired':pair,'gains':g,'losses':l,
             'histories_with_gain':sum(bool(z[1]&~y[1]) for h,y,z in V),
             'histories_with_loss':sum(bool(y[1]&~z[1]) for h,y,z in V)}
 assert pair[1]-pair[0]==g-l
print(json.dumps({'scopes':compare,'summary':summary},sort_keys=True,separators=(',',':')))
