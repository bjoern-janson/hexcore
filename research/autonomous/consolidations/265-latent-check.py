from fractions import Fraction as Q
import itertools,json,sys
x=json.load(open(sys.argv[1]))
mounts=((2,2),(3,2),(2,3),(3,3))
expected=[False,False,True,False,False,True,True,True]
rows=list(itertools.product(mounts,('B','C')))
assert len(rows)==len(x['forward'])==len(x['archival'])==8
for z,d,f,v in zip(rows,x['archival'],x['forward'],expected):
    (b,c),key=z
    a,s=(Q(1),Q(3,2)) if key=='B' else (Q(3,2),Q(1))
    assert d['entry']==str(a/c+s/b) and d['entry_ok']==d['whole']==v
    # Positive x,y and known endpoint strain. Denominator is concave;
    # every bound is affine numerator against positive coefficient times D,
    # hence nonnegative at both ends proves entire interval. For lower
    # x, positivity is directly affine. Deduce all full-stroke verdicts.
    def at(t):
        a,b0,c0=t,b-t,c
        det=a*b0+(a+b0)*c0
        y=((a+c0)*s-a*a0)/det
        dx=(a0-(a*y))/ (a+c0)
        nx=y+dx
        return 0<=nx<=1 and abs(y)<=1 and abs(dx)<=1
    a0=a
    assert (at(0) and at(1))==v
    assert f['state']==[b,c] and f['scope']==key and f['both_old'] and f['keep']==v and not f['reset']
print('16 retrospective and 16 forward verdicts verified; ready-state mapping and two boundary force checks agree.')
