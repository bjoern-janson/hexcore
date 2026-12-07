import csv,itertools,json,sys,zipfile
from pathlib import Path
loc=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent.parent/'experiments'
def data(id):
    with zipfile.ZipFile(next(loc.glob(id+'-*/evidence.zip'))) as z:
        body=z.read(next(name for name in z.namelist() if name.endswith('/results.csv')))
    return tuple(csv.DictReader(body.decode().splitlines()))
arch=data('2669');ahead=data('2670')
result={'retrospective':[],'prospective':[]}
for a,x,g in itertools.product(('3','99'),('0','1'),('high','hidden')):
    bench,proof=(next(int(w['served']) for w in arch if (w['A'],w['backed'],w['scope'],w['H'],w['arm'])==(a,x,g,'4',m))
                 for m in ('bench','proof'))
    result['retrospective'].append(dict(original=int(a),backup=int(x),scope=g,bench=bench,proof=proof))
for r,x,h in itertools.product(('same','replacement'),('0','1'),('2','4')):
    witness,receipt=(next(int(w['served']) for w in ahead if (w['regime'],w['backup'],w['H'],w['original'],w['request'],w['arm'])==(r,x,h,'99','2',m))
                     for m in ('witness','receipt'))
    result['prospective'].append(dict(regime=r,backup=int(x),deadline=int(h),witness=witness,receipt=receipt))
print(json.dumps(result,indent=2))
