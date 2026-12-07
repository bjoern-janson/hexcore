import csv,itertools,json,sys,zipfile
from pathlib import Path
loc=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent.parent/'experiments'
def data(id):
    with zipfile.ZipFile(next(loc.glob(id+'-*/evidence.zip'))) as z:
        body=z.read(next(name for name in z.namelist() if name.endswith('/results.csv')))
    return tuple(csv.DictReader(body.decode().splitlines()))
arch=data('2678');ahead=data('2680')
out={'retrospective':[],'prospective':[]}
for p,e,c in itertools.product(('1','2'),('2','3'),('kept','withdrawn')):
    x,y=(next(int(w['joint']) for w in arch if (w['p'],w['E'],w['custody'],w['T'],w['H'],w['K'],w['regime'],w['arm'])==(p,e,c,'0','2','1','fixed',a))
         for a in ('product','receipt'))
    out['retrospective'].append(dict(p=int(p),energy=int(e),custody=c,product=x,receipt=y))
for p,e,c in itertools.product(('1','2'),('2','3'),('work','pose')):
    x,y=(next(int(w['joint']) for w in ahead if (w['p'],w['E'],w['contract'],w['T'],w['H'],w['dwell'],w['charge'],w['regime'],w['arm'])==(p,e,c,'0','2','1','1','fixed',a))
         for a in ('funded','receipt'))
    out['prospective'].append(dict(p=int(p),energy=int(e),contract=c,funded=x,receipt=y))
print(json.dumps(out,indent=2))
