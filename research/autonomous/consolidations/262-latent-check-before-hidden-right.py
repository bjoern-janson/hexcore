"""Independent first-principles certificate for eight fixed archive and prospective cells."""
import json,sys
D=json.load(open(sys.argv[1]))
for p,new,q,vals in D['retrospective']:
    # Released aperture at both sources does not identify whether there was a physical prior load.
    # No queue and missing observed new left pulse could be absent or a true early pulse suppressed.
    # Only a true received new positive, or complete timed queue, removes this ambiguity.
    got=bool(new and (not p or q))
    known=bool(q or got)
    assert vals==[[int(known),int(known)],[int(known),0]]
for site,lead,dest,v in D['prospective']:
    # By D2 and F3 with one dispatcher, pack, spare launch, actual attach and cargo dispatch
    # require four separate slots but only 0,1,2 exist. Same-site joint launch saves exactly one.
    assert v==[[False,False],[site==dest,False]]
    assert lead in (0,1)
assert all(len(D[k])==8 for k in ('retrospective','prospective'))
print('PASS: independently checked observation collision and same-path protection costs in both eight-case external comparisons')
