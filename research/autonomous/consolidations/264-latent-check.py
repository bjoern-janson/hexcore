"""Independent observation deadline and budget certificates."""
import json,sys
D=json.load(open(sys.argv[1]))
for lat,d,verdict in D['retrospective']:
    # Four stored states require source identity. The physical report and actual decode
    # consume lat+1; the delivered tag adds a separate tick.
    assert verdict==[int(lat+1<=d),int(lat+2<=d)]
for h,task,budget,verdict in D['prospective']:
    # Three states suffice only after all three physically distinct anonymous arrivals.
    reads=3-h
    p=int(task=='RP')
    exact=reads<=budget
    done=reads+p<=budget and reads+1+p<=4
    assert verdict==[[int(exact),int(done)],[1,1]]
assert all(len(D[k])==8 for k in ('retrospective','prospective'))
print('PASS: independently verified origin deadline and real receive-versus-act bounds on both paired eight-cell studies')
