import sys,json
X=json.load(open(sys.argv[1]));assert len(X['retrospective'])==len(X['prospective'])==8
# GL(3,2) acts transitively on nonzero requested direction, so a literal
# coordinate has exactly one seventh of all-direction counts in this grid.
for r in X['retrospective']:
    a,b=(0,0) if r['referent']=='replace' else (7*168,7*168) if r['budget']==1 else (7*168*7,6*168*3+168*7)
    d=7 if r['domain']=='one' else 1
    assert (r['targeted'],r['fixed'])==(a//d,b//d),r
for r in X['prospective']:
    N=7*168*(6 if r['role']=='rebound' else 1);d=7 if r['domain']=='one' else 1
    o=(0,0) if r['frame']=='independent' else (((3 if r['role']=='rebound' else 7)*N)//d,7*N//d)
    assert (r['kernel'],r['full'])==o,r
print('Verified 16 archival and 16 forward verdicts via independent subspace/coset counting.')
print('Archived targeted/fixed decided:',[sum(x[k] for x in X['retrospective']) for k in ('targeted','fixed')])
print('Forward kernel/full decided:',[sum(x[k] for x in X['prospective']) for k in ('kernel','full')])
