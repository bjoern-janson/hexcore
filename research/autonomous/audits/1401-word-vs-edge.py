"""Independent exact check: no inputs from a held-out task are used for fitting."""
from collections import Counter, defaultdict
from itertools import product, permutations

def path(a, b, word):
    p=0; seen=set()
    for c in word:
        seen.add((p,c))
        p=(a,b)[c][p]
    return p,seen

def wordset(lo,hi):
    return [w for n in range(lo,hi+1) for w in product((0,1),repeat=n)]

def machines():
    for a in product(range(4),repeat=4):
        if len(set(a))!=2 or any(a[a[i]]!=a[i] for i in range(4)):continue
        for b in permutations(range(4)):
            if all(b[i]!=i and b[b[i]]==i for i in range(4)):yield (a,b)

def stats(training):
    held=[w for w in wordset(3,4) if w not in training]
    cells=defaultdict(list)
    for m in machines():
        ends,edges=zip(*(path(*m,w) for w in training))
        all_contacts=(0,1)+ends
        equality=tuple(all_contacts.index(v) for v in all_contacts)
        key=(tuple(v%2 for v in ends),equality)
        cells[key].append((m,set.union(*edges)))
    s=Counter(); witness=None
    for worlds in cells.values():
        for w in held:
            draws=Counter(); subset=Counter(); words=[]
            for m,seen in worlds:
                dest,edges=path(*m,w);draws[dest]+=1
                if edges-seen:subset[dest]+=1; words.append([m,sorted(edges-seen),dest])
            s['seen_edges']+=sum(draws.values())-sum(subset.values())
            s['all']+=sum(draws.values())
            s['all_safe']+=sum(draws.values())*(len(draws)==1)
            if subset:
                s['new_edge']+=sum(subset.values())
                s['new_safe']+=sum(subset.values())*(len(draws)==1)
                s['new_safe_even_if_given_subset']+=sum(subset.values())*(len(subset)==1)
                s['new_best_even_if_given_subset']+=max(subset.values())
                if len(subset)>1 and witness is None:witness=(w,words)
    return dict(s),witness

if __name__=='__main__':
    short=wordset(0,2); extended=short+[(0,0,1),(0,1,0),(1,0,1),(1,1,0)]
    a,aw=stats(short);b,bw=stats(extended)
    assert list((a[k],b[k]) for k in ('all','all_safe','seen_edges','new_edge','new_safe','new_safe_even_if_given_subset','new_best_even_if_given_subset'))==[
      (1728,1440),(1668,1428),(1392,1284),(336,156),(276,144),(276,144),(306,150)]
    print(a,b,aw,bw,sep='\n')
