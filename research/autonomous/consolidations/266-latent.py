import csv,itertools,json,sys,zipfile
from pathlib import Path
loc=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent.parent/'experiments'
def data(id):
    with zipfile.ZipFile(next(loc.glob(id+'-*/evidence.zip'))) as z:
        body=z.read(next(name for name in z.namelist() if name.endswith('/results.csv')))
    return tuple(csv.DictReader(body.decode().splitlines()))
arch=data('2659');ahead=data('2660')
result={'retrospective':[],'prospective':[]}
for inv,g in itertools.product(('1110','2100','1200','0003'),('0','1')):
    typed,universal=(next(int(x['forward']) for x in arch if (x['inventory'],x['goal'],x['old'],x['H'],x['K'],x['arm'])==(inv,g,'-1','4','0',a))
                     for a in ('typed','pool'))
    result['retrospective'].append(dict(stock=inv,goal=int(g),typed=typed,universal=universal))
for e,g in itertools.product(('04','02','03','24'),('0','1')):
    retained,unmounted=(next(int(x['forward']) for x in ahead if (x['history'],x['goal'],x['old'],x['H'],x['lift'],x['release'],x['arm'])==(e,g,'-1','4','0','0',a))
                        for a in ('earned','reset'))
    result['prospective'].append(dict(edge=e,goal=int(g),retained=retained,unmounted=unmounted))
print(json.dumps(result,indent=2))
