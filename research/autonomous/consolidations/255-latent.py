"""Reproduce the two sealed 64-pair primary samples from canonical study exports."""
import hashlib,json,pathlib,sys,zipfile
here=pathlib.Path(__file__).resolve().parent
def read(n,slug,filename):
    p=pathlib.Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent/'experiments'
    with zipfile.ZipFile(p/f'{n}-{slug}'/'evidence.zip') as A:
        return json.loads(A.read(next(k for k in A.namelist() if k.endswith('/'+filename))))
def hashkey(k):
    return hashlib.sha256(json.dumps(k,separators=(',',':'),ensure_ascii=True).encode('ascii')).hexdigest()
def process(items):
    sel=sorted(items,key=lambda row:hashkey(row[0]))[:64]
    if len(sel)<64:return {'status':'unavailable','rows':[]}
    return {'status':'complete','rows':sel,'gains':sum(b>a for _,a,b in sel),
     'first_witness':next((k for k,a,b in sel if b>a),None),'primary_comparisons':2*len(sel)}
old=([k,int(v[0]>0),int(v[1]>0)]
     for k,v in read(2549,'native-guarded-source-inference','raw.json')[1] if k[1:3]==[15,0] and 2<=k[-1]<=6 and k[3]<k[-1])
def eligible(k):
    f,e,B,q,wire,dist,R,early,D=k
    if f>=4 or e!=0 or q!=1 or early<2:return False
    modebits=(5,2,3,1)[f]
    required=(2+wire-1)//wire+dist+int(B==3)*(1+dist)
    return max(R,required)+(modebits+wire-1)//wire+2<=D
new=([k,int(v[0][0]<=2 and bool(v[0][3])),int(v[2][0]<=2 and bool(v[2][3]))]
     for k,v in read(2550,'native-late-context-portfolio','raw-calendar.json') if eligible(k))
print(json.dumps({'retro':process(old),'forward':process(new)},indent=1))
