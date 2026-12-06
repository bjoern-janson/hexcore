"""Reproduce the two sealed 64-pair primary samples from study exports."""
import hashlib,json,pathlib,sys,zipfile
here=pathlib.Path(__file__).resolve().parent
def read(n,slug):
    p=pathlib.Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent/'experiments'
    with zipfile.ZipFile(p/f'{n}-{slug}'/'evidence.zip') as A:
        return json.loads(A.read(next(k for k in A.namelist() if k.endswith('/raw.json'))))
def hashkey(k):
    return hashlib.sha256(json.dumps(k,separators=(',',':'),ensure_ascii=True).encode('ascii')).hexdigest()
def process(items):
    sel=sorted(items,key=lambda row:hashkey(row[0]))[:64]
    if len(sel)<64:return {'status':'unavailable','rows':[]}
    return {'status':'complete','rows':sel,'gains':sum(b>a for _,a,b in sel),
     'first_witness':next((k for k,a,b in sel if b>a),None),'primary_comparisons':2*len(sel)}
old=([k,int(v[4][4]<=8),int(v[5][4]<=8)] for k,exists,v,_ in read(2539,'native-joint-residual-actuation')[1] if exists and k[:2]!=k[2:])
new=([k,int(v[1][4]<=8),int(v[10][4]<=8)] for k,exists,v in read(2540,'native-live-output-equivalence') if exists and k[:2]!=k[2:])
print(json.dumps({'retro':process(old),'forward':process(new)},indent=1))
