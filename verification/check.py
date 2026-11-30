"""Check every proper incidence set for integral positive deficit samples."""
from itertools import combinations
from math import ceil
tested=0
for q in range(4,8):
    for d in range(q,13):
        for cuts in combinations(range(1,d),q-1):
            ends=(0,*cuts,d)
            deficit=[ends[i+1]-ends[i] for i in range(q)]
            for bits in range(1<<q):
                members=[i for i in range(q) if bits>>i&1]
                numerator=sum(d-deficit[i] for i in members)
                bound=(numerator+d-1)//d
                assert bound==min(len(members),q-1)
                tested+=1
print(f"{tested} exact incidence and deficit combinations satisfy the coordinate bound.")
