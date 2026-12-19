from pathlib import Path
from decimal import Decimal as D, getcontext
from math import log2
import json
getcontext().prec=60
def kernel(m):
 n=12*(m-1)//2
 from math import comb
 return [D((2 if k else 1)*sum((-1)**j*comb(12,j)*comb(n+k-j*m+11,11) for j in range((n+k)//m+1)))/D(m**12) for k in range(n+1)]
out={}
for line in Path('high.txt').read_text().splitlines():
 k,*r=line.split()
 v=[sum(D(float.fromhex(y)) for y in x.split(',')) for x in r]
 s=[sum(a*b for a,b in zip(v,kernel(m))) for m in [6,12,24,48]]
 e=[log2(x/y) for x,y in zip(s,s[1:])]
 print(k,*map(float,s),e)
 out[k]=dict(S=list(map(float,s)),estimates=e)
Path('high.json').write_text(json.dumps(out,indent=1)+'\n')
