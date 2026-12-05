from collections import defaultdict,deque
import json
D=dict(zip("UDLR",(-6,6,-1,1)))
start=(10,16,15)
goals=(21,5)
wall=8
def adjacent(x,y):
    return 0<=y<24 and abs(x//6-y//6)+abs(x%6-y%6)==1
def walk(x,code):
    a,*c=x;d=D[code];u=a+d
    if not adjacent(a,u) or u==wall:return
    if u not in c:return (u,*c),0
    v=u+d
    if adjacent(u,v) and v!=wall and v not in c:
        return (u,*(v if z==u else z for z in c)),1
def capped(P,W):
    root=(start,0,0);Q=deque([root]);seen={root};terminal=[]
    while Q:
        s,a,b=Q.popleft()
        if s[1:]==goals:terminal.append((s,a,b))
        for d in D:
            x=walk(s,d)
            if x is None:continue
            u,p=x;n=u,a+p,b+1-p
            if n[1]<=P and n[2]<=W and n not in seen:
                seen.add(n);Q.append(n)
    return len(seen),len(terminal)
def pareto():
    T=defaultdict(set);T[start].add((0,0));Q=deque([(start,0,0)])
    labels=0
    while Q:
        x,p,w=Q.popleft()
        if (p,w) not in T[x]:continue
        labels+=1
        for e in D:
            z=walk(x,e)
            if z is None:continue
            y,q=z;b,c=p+q,w+1-q
            if any(u<=b and v<=c for u,v in T[y]):continue
            T[y]={s for s in T[y] if not (b<=s[0] and c<=s[1])}
            T[y].add((b,c));Q.append((y,b,c))
    done=set().union(*(s for x,s in T.items() if x[1:]==goals))
    return sorted(a for a in done if not any(b!=a and b[0]<=a[0] and b[1]<=a[1] for b in done)),labels
paths=["DRDLUULULLDDRRRDRUU","DRDLLUUDLLDRLUUURRR","DRDLULLDLUULURRRR"]
observed=[]
for text in paths:
    x=start;p=0
    for ch in text:
        x,k=walk(x,ch);p+=k
    assert x[1:]==goals
    observed.append((p,len(text)-p))
assert observed==[(6,13),(8,11),(10,7)]
assert capped(8,10)==(10397,0) and capped(8,11)==(14876,2) and capped(7,11)[1]==0
assert all(sum(a)==2*b for a,b in zip(zip(observed[0],observed[2]),(8,10)))
front,labels=pareto()
print(json.dumps(dict(literal_budgets=observed,capped=[capped(8,10),capped(8,11),capped(7,11)],pareto=front,settled_labels=labels),indent=2))
