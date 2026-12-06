from itertools import product
from collections import Counter
import json
C=Counter();w=[]
pairs=list(product(range(2),repeat=2))
for formation,job,rev,capacity,oneway,cut in product(pairs,pairs,(False,True),(1,2),(False,True),(-1,0,1)):
 def local(p):
    touched=[p[j]==job[j] and cut!=j for j in (0,1)]
    new=all(touched) and (not rev or not oneway)
    return new,int(new and capacity==2)
 key=[formation,job,rev,capacity,oneway,cut]
 latched={i:formation[i] for i in range(2) if cut!=i}
 inserted=all(latched.get(i)==v for i,v in enumerate(job)) and not (rev and oneway)
 # Ordinary independent on/off latches, wired in series, use the same return-conductor seats.
 ordinary=int(inserted)+1<=capacity and inserted
 native,yes=local(formation)
 assert (inserted,ordinary)==(native,bool(yes))
 C['cases']+=1
 C['native_conducts']+=native
 C['native_joint']+=yes
 C['same_authority_ties']+=1
 C['conducts_but_no_joint']+=native and not yes
 for p in pairs:C['fixed_joint_'+''.join(map(str,p))]+=local(p)[1]
 if yes and len(w)<2:w.append(key)
print(json.dumps(dict(metrics=C,witnesses=w),sort_keys=True,separators=(',',':')))
