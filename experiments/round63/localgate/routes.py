"""Translate certified routes to per-layer direction tables and check all endpoints."""
from pathlib import Path
import json
root=Path(__file__).resolve().parent
paths={1:json.loads((root/'symmetric.json').read_text())[1]['paths'],2:json.loads((root/'double10.json').read_text())}
def table():
    lookup={}
    for variant in (0,1):
        orientation=(-1)**variant
        for n in range(-2,3):
            for i in range(25):
                y,z=divmod(i,5)
                letters=paths[abs(n)][i] if n else ''
                sign=1 if orientation*n>=0 else -1
                letters=letters if sign==1 else letters[::-1]
                x=[0,y*orientation,z*orientation];zeta=[0]*3
                for stage,d in enumerate(letters.ljust(10,'0')):
                    index=(variant,n,stage,x[1]%5,x[2]%5)
                    assert index not in lookup
                    digit=int(d)
                    j=0 if not digit else (digit-1)//2
                    s=0 if not digit else sign*orientation*(-1 if digit%2 else 1)
                    lookup[index]=(2*j+1+(s>0)) if s else 0
                    a,b=(j+1)%3,(j+2)%3
                    zeta[a]=(zeta[a]+3*s*x[b])%5;zeta[b]=(zeta[b]-3*s*x[a])%5
                    x[j]+=s
                assert x==[n,y*orientation,z*orientation]
                assert zeta==[0,(-3*n*x[2])%5,(3*n*x[1])%5]
    assert len(lookup)==2500
    return [lookup[key] for key in sorted(lookup)]
