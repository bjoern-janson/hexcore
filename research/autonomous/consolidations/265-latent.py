from fractions import Fraction as R
import csv,itertools,json,sys,zipfile
from pathlib import Path
loc=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent.parent/'experiments'
zpath=next(loc.glob('2650-*/evidence.zip'))
with zipfile.ZipFile(zpath) as z:
    body=z.read(next(name for name in z.namelist() if name.endswith('/results.csv'))).decode()
rows=list(csv.DictReader(body.splitlines()))
def whole(b,c,A,B):
    # Three exact interpolation constraints plus critical point if interior.
    def terms(t):
        a=t;u=b-t
        d=a*u+a*c+u*c; x=(u+c)*A+c*B;y=c*A+(a+c)*B
        return (x,2*d-x,d-x,d+x,d-y,d+y,d-(x-y),d+(x-y))
    for L,M,U in zip(*(terms(t) for t in (0,R(1,2),1))):
        q=2*(L+U-2*M); r=U-L-q
        if min(L,U)<0 or q>0 and -2*q<r<0 and 4*L*q<r*r:return False
    return True
old={'B':(R(1),R(1,2)),'C':(R(3,2),-R(1,2))}
fixed=((2,2,'B','C'),(3,2,'Bp','C'),(2,3,'B','Cp'),(3,3,'Bp','Cp'))
out={}
out['archival']=[];out['forward']=[]
for (b,c,x,y),u in itertools.product(fixed,old):
    A,B=old[u];entry=A/c+(A+B)/b
    out['archival'].append({'b':b,'c':c,'scope':u,'entry':str(entry),'entry_ok':entry<=1,'whole':whole(b,c,A,B)})
    keep,reset=(next(w for w in rows if (w['h1'],w['h2'],w['stock'],w['D'],w['loss'],w['load'],w['arm'])==(x,y,'4','1','0',u,arm))
                for arm in ('leave','reset'))
    out['forward'].append({'history':[x,y],'scope':u,'state':[int(k)+1 for k in keep['previous']],
                           'both_old':keep['old']=='2','keep':bool(int(keep['first'])),'reset':bool(int(reset['first']))})
print(json.dumps(out,indent=2))
