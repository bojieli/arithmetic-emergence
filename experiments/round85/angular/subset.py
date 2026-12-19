"""Select common late profiles for an independent check of axial coefficients."""
from pathlib import Path
from array import array
import json,math
def read(p):
    a=array('d');a.frombytes(Path(p).read_bytes());return a
N=256*61
def full(q,k):
    labels=(-1,0,1,2) if k==0 else (-1,1,2)
    T=read(f'../../round81/twist/p{q}_{k}.bin')
    def single(i):
        return [math.fsum(T[(i*N+61*t+j)*2+1] for t in range(216,256))/40 for j in range(61)]
    U={(a,b):single(i*len(labels)+j) for i,a in enumerate(labels) for j,b in enumerate(labels)}
    return {(a,b):[math.fsum((x,-y,-z,v)) for x,y,z,v in zip(s,U[a,-1],U[-1,b],U[-1,-1])]
            for (a,b),s in U.items() if min(a,b)>=0}
def B():
    d=read('../../round84/mixed/fields.bin')
    return {(q,b):[math.fsum(d[((q*3+b)*N+61*t+j)*6+k] for t in range(216,256) for k in (3,4,5))/40 for j in range(61)]
            for q in range(3) for b in range(3)}
if __name__=='__main__':
    bcurves=B();records=[]
    for q in range(3):
        pos=full(q,0);neg=full(q,1)
        for (a,b),s in pos.items():
            anti=[(u-v)*.5 for u,v in zip(s,neg[a,b])] if a*b else None
            records.append(dict(q=q,a=a,b=b,direct=s,odd=anti,B=bcurves[q,b]))
    Path('baseline.json').write_text(json.dumps(records,indent=1)+'\n')
