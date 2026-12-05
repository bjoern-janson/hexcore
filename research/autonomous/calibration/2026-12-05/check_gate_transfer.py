"""Finite bridge check, not a check of the asymptotic list-volume theorem."""
from itertools import product
from json import dumps

bits = (0, 1)
words = tuple(product(bits, repeat=2))
internal = tuple(product(bits, repeat=5))

def gate(table, a, b):
    return (table >> (2*a+b)) & 1

counts = []
for topology in ("distinct_consumers", "repeated_input"):
    hits = total = 0
    for A, B, C in product(range(16), repeat=3):
        for x, y in words:
            a = gate(A, x, y)
            want = gate(C, a, gate(B, a, y) if topology == "distinct_consumers" else gate(B, a, a))
            # a0,a1,a2 are distinct wires tied by a trivalent equality;
            # b and c are the second and third gates' respective output wires.
            contract = 0
            completions = 0
            for a0, a1, a2, b, c in internal:
                one = (a0 == gate(A, x, y)) * (a0 == a1 == a2)
                if topology == "distinct_consumers":
                    one *= (b == gate(B, a1, y)) * (c == gate(C, a2, b))
                else:
                    # Explicit extra equality splits the second copy again.
                    one *= sum((a2 == u == v) * (b == gate(B, a1, u))
                               * (c == gate(C, v, b)) for u, v in words)
                completions += one
                contract += one*c
            assert completions == 1
            assert contract == want
            assert contract % 2 == want and contract % 3 == want
            hits += want
            total += 1
    counts.append({"topology": topology, "truth_values_checked": total, "accepting": hits})
print(dumps({"counts": counts, "fields": ["GF(2)", "GF(3)"],
             "scope": "exact contraction on two three-gate templates; not the geometric bound"}, indent=2))
