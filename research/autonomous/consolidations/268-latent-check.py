import itertools,json,sys
D=json.load(open(sys.argv[1]))
assert len(D['retrospective'])==len(D['prospective'])==8
def compute(p,E,hold):
    count=0
    for A,b,C in itertools.product(range(1,4),repeat=3):
        d=A-C
        if abs(d-p)>1:continue
        for v in (-1,1):
            x=d+v
            if not(-2<=x<=2 and abs(x-p)<=2 and x-p<=E and p-x<=p):continue
            count+=1
            if not hold or abs(x)>1:continue
            y=d-v
            if not -2<=y<=2:continue
            motor=E-max(0,x-p);returns=p-max(0,p-x)
            if y-x<=motor and x-y<=returns:count+=1
    return count
for row in D['retrospective']:
    assert row['product']==compute(row['p'],row['energy'],row['custody']=='kept')
    assert row['receipt']==compute(row['p'],row['energy'],False)
for row in D['prospective']:
    # Exact opposite demand cannot hold both simultaneously at final tick,
    # and dwell consumes another. A one-unit buffer cannot cover two.
    ex=compute(row['p'],row['energy'],False)
    assert row['funded']==row['receipt']==ex
print('Verified 16 archival and 16 prospective verdicts by physical motion/consumption bounds.')
print('Archived product/receipt joint worlds:',[sum(x[k] for x in D['retrospective']) for k in ('product','receipt')])
print('Forward funded/receipt joint worlds:',[sum(x[k] for x in D['prospective']) for k in ('funded','receipt')])
