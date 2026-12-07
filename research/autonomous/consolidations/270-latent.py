import json,pathlib,sys,itertools,collections
loc=pathlib.Path(sys.argv[1])
ret=collections.Counter()
for seq,k,side,d,a,n,o,live,window,g in json.loads((loc/'hx2699/raw.json').read_text()):
    if n not in (3,4) or o not in (3,4) or not window: continue
    for i,x in enumerate(g):ret[n,o,live,i]+=x
fwd={}
for n,o,window,mob,piv,hinge,same,tap,extra,bracket,g in json.loads((loc/'hx2700/raw.json').read_text()):
    if n in (3,4) and o in (3,4) and (window,piv,hinge,same,tap,extra,bracket)==(1,1,1,1,1,0,0):
        fwd[n,o,mob]=g
pairs=[(n,o,live) for n,o,live in itertools.product((3,4),(3,4),(0,1))]
print(json.dumps({'retro':[(*s,*(ret[(*s,i)] for i in [1,2,3,4])) for s in pairs],
    'forward':[(*s,*(fwd[s][i] for i in [3,2,5,6])) for s in pairs]},indent=2))
