"""Post-outcome CPU-budget reference; not the source of the sealed exact claims.
Each arm gets 0.35 CPU seconds over the same shuffled decoder order, with
eight physical masks or eight literal actuator graphs per decoder. Literal
query: find an equal-stock reachable alias or a twice-robust graph/coder pair.
No novelty-rate claim; independently verified proof/exhaustion stays primary.
"""
import json, random, sys, time
from itertools import combinations
B=json.load(open(sys.argv[1]))[0]
random.Random(2380).shuffle(B)
ops=[[1,2,4]+[v for i,v in enumerate((3,5,6)) if g>>i&1] for g in range(8)]
def menu(F,s,ok):
    seen={s};q=[s];out=set();a=F[s]
    while q:
        x=q.pop()
        for v in ok:
            if x&v:continue
            u=x|v
            if F[u]!=a:out.add(F[u])
            elif u not in seen:seen.add(u);q.append(u)
    return out
def forward(F):
    win=0
    for A in ops:
        options={}
        for s in (1,2,4):
            options[F[s]]=len(menu(F,s,A))==3
        win+=len(options)==3 and 0 not in options and all(options.values())
    return win
def retro(F):
    bank={};count=0
    for s in range(8):
        if s and not any(F[x] for x in range(1,8) if x&s==x):continue
        k=(F[s],s.bit_count());u=menu(F,s,ops[0])
        count+=sum(x!=u for x in bank.setdefault(k,[]));bank[k].append(u)
    return count
out={}
for fn in (retro,forward):
    t=time.process_time(); n=hits=0;first=None
    for F in B:
        y=fn(F);n+=1
        if y and first is None:first=n
        hits+=y
        if time.process_time()-t>=.35:break
    out[fn.__name__]=dict(cpu_seconds=time.process_time()-t,decoders=n,conditions=n*8,witnessed_cases=hits,first_nonzero_decoder=first)
print(json.dumps(out,indent=2,sort_keys=True))
