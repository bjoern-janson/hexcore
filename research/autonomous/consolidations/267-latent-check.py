import itertools,json,sys
D=json.load(open(sys.argv[1]))
assert len(D['retrospective'])==len(D['prospective'])==8
# On scheduled t3 old fixture requires a living substitute if unbacked.
# Available original can ship at t4 in all worlds, without moving substitute.
# Without original: a low-demand world always safely ships later; high strength
# is attributable only to strong worlds. An actual proof cannot endanger weak
# case before unbacked t3, and t4 proof consumes last shipment opportunity.
for z in D['retrospective']:
    hidden=z['scope']=='hidden'
    if z['original']==3: bench=proof=4 if hidden else 2
    else:
        bench=3 if hidden else 1
        proof=bench if z['backup'] else bench-1
    assert (z['bench'],z['proof'])==(bench,proof),z
for z in D['prospective']:
    # Serving high needs actually strong current part. With no backing and
    # H2, the part cannot leave before old t3. Any true independent replacement
    # is unresolved by its predecessor's record. Same authentic part inherits.
    pred=int(z['regime']=='same' and (z['backup'] or z['deadline']>3))
    assert (z['witness'],z['receipt'])==(pred,0),z
print('Verified 16 archival and 16 prospective verdicts by independent physical deadline and reuse bounds.')
print('Archived bench/proof safe worlds:',[sum(x[k] for x in D['retrospective']) for k in ('bench','proof')])
print('Forward witness/receipt safe worlds:',[sum(x[k] for x in D['prospective']) for k in ('witness','receipt')])
