from pathlib import Path
import numpy as np
for tag in ('results','edge1','edge2','fixed'):
    lines=[np.fromstring(x,sep=' ') for x in Path(tag+'.txt').read_text().splitlines()[1:]]
    print(tag)
    print('case count, max FD mismatch at eps=2e−6 and 1e−6',len(lines),[max(v[j] for v in lines if len(v)==15) for j in (13,14)])
    cases=sorted({(x[0],x[2]) for x in lines})
    for d,q in cases:
        y=[x for x in lines if (x[0],x[2])==(d,q)]
        z=[x for x in y if x[3]==.2 and x[4]==.005]
        assert len(z)==2 and len(y)==12
        print('d q, max field phase at .005, phase at .01, gain slope dispersion and min amp',int(d),round(q,5),*[max(x[j] for x in z) for j in [8,9]],max(x[9] for x in y if x[4]==.01),np.ptp([x[10] for x in z]),min(x[6] for x in z))
