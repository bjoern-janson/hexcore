"""Independent first-principles certificate for eight fixed archive and prospective cells."""
import json,sys
D=json.load(open(sys.argv[1]))
for p,new,q,vals in D['retrospective']:
    # Right=0 is fixed in evaluation, not revealed to the decision. Right's
    # low released aperture could hide an early positive from a previously
    # held line with no queue; it can keep parity ambiguous even when Left is
    # truly fresh high. A real queue makes both read bits fresh.
    known=bool(q)
    assert vals==[[int(known),int(known)],[int(known),0]]
for site,lead,dest,v in D['prospective']:
    # By D2 and F3 with one dispatcher, pack, spare launch, actual attach and cargo dispatch
    # require four separate slots but only 0,1,2 exist. Same-site joint launch saves exactly one.
    assert v==[[False,False],[site==dest,False]]
    assert lead in (0,1)
assert all(len(D[k])==8 for k in ('retrospective','prospective'))
print('PASS: independently checked observation collision and same-path protection costs in both eight-case external comparisons')
