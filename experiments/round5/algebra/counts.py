from itertools import product
from collections import Counter
def check_signatures():
    counts=Counter()
    for tail in product(range(4),repeat=7):
        path=(0,)+tail
        if any((path[i]-path[i-1])%4==2 for i in range(8)):continue
        x=y=z=0
        for j in path:
            if j%2:y+=2-j;z+=(2-j)*x
            else:x+=1-j
        if (x,y,z)==(0,0,0):
            counts[path[:2]]+=1
            counts[path[:3]]+=1
    assert [counts[0,j] for j in (0,1,3)]==[2,7,7]
    for j in (1,3):
        assert [counts[0,j,k] for k in (0,j,2)]==[1,1,5]
    return {str(k):v for k,v in sorted(counts.items())}
