import json,pathlib,sys,itertools
root=pathlib.Path(sys.argv[1])
p={tuple(k):v for k,v in json.loads((root/'hx2719/raw.json').read_text())}
q={tuple(k):v for k,v in json.loads((root/'hx2720/raw.json').read_text())}
grid=list(itertools.product((1,2),(0,1),(0,1)))
retro=[];forward=[]
for due,origin,held in grid:
    base=p[2,3,3,due,1,1,1,origin,1,1,held,'hold']
    x=p[2,3,3,due,1,1,1,origin,1,1,held,'earned']
    retro.append([due,origin,held,base[3],x[3],x[4],x[5]])
    role=('reader','anchored')[held]
    base=q[2,3,3,due,origin,1,1,1,1,1,0,role,'hold']
    x=q[2,3,3,due,origin,1,1,1,1,1,0,role,'mandated']
    forward.append([due,origin,held,base[3],x[3],x[4],x[5]])
print(json.dumps(dict(retro=retro,forward=forward),indent=2))
