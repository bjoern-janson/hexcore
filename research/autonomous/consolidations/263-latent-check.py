"""Independent genuine stroke coverage proofs for two eight-cell comparisons."""
import json,sys
D=json.load(open(sys.argv[1]))
for q,end,fit,vals in D['retrospective']:
    # Three mandatory maintenance strokes. With only one remaining stroke,
    # no distinct power trip and report. Joint requires exactly aligned causes.
    assert vals==[False,bool(q==1 and end and fit)]
for p,h,c,vals in D['prospective']:
    # At t=0 only a co-start can make old A1, later A2 and B3.
    # Known match permits it without a setter; mismatching support requires actual
    # clearance and supported during first stroke. The robust policy must permit both.
    assert vals==[[p==0,False],[p==0 or bool(h and c),bool(h and c)]]
assert all(len(D[k])==8 for k in ('retrospective','prospective'))
print('PASS: independently checked causal endpoint and old-motion timing in both eight-case comparisons')
