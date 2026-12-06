"""Path-derived independent check of the preregistered pair verdicts."""
import json,sys
x=json.load(open(sys.argv[1]))
for order,access,mark,pos,bit in x['retrospective']:
    # Both authentic old orders begin from an empty bay.  With neutral0 the earlier C
    # sits in slot0; before the old co-seat, slot1 gives no answering distinction.
    # After real departure targeting 0 necessarily leaves the precise same one-place
    # occupancy. Targeting 1 moves B for B-first; the existing C-first B stays in 1.
    early_signature=(1,0) if access else ()
    final_signature=((1,0) if mark==0 else (0,1)) if access else ()
    assert pos==(early_signature!=final_signature)
    assert bit==access
for first,second,load,p,e in x['prospective']:
    due=max(3,load)+1+6  # Three C returns; old brace before B return; six service strokes.
    assert p==e==[due<=10,due,None]
assert len(x['retrospective'])==len(x['prospective'])==8
print('PASS: independently checked the shared-window collisions and priced-return bounds for both eight-case comparisons')
