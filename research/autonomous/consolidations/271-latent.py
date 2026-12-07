import json,pathlib,sys,itertools
root=pathlib.Path(sys.argv[1])
p={tuple(k):v for k,v in json.loads((root/'hx2709/raw.json').read_text())}
q={tuple(k):v for k,v in json.loads((root/'hx2710/raw.json').read_text())}
grid=list(itertools.product((1,2),(0,1),(0,1)))
print(json.dumps({
 'retro':[[*k,p[(*k,0)][3],p[(*k,1)][3],p[(*k,0)][1],p[(*k,1)][1]] for k in grid],
 'forward':[[*k,*q[(*k,2,3,1,1,1,1)][3:5],q[(*k,2,3,1,1,1,1)][1],q[(*k,2,3,1,1,1,1)][6]] for k in grid]
},indent=2))
