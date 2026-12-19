from itertools import product
from collections import Counter
import json
from pathlib import Path
tags=['0'+''.join(p) for p in product('01234',repeat=4)]
ref='01234'
def affine(s):return s[1]!='0' and all(int(t)==(int(s[1])*i)%5 for i,t in enumerate(s))
alts=[s for s in tags if not affine(s)]
sites=[-2,-1,1,2]
def coefficients(tag,b=0,hidden=False):
 out=[]
 for x in sites:
  a=[(int(tag[(1 if x>0 else -1)*i])+b)%5 for i in range(abs(x)+1)]
  v=Counter((p-q)%5 for p in a for q in a) if hidden else Counter(a)
  # Reduction modulo the cyclotomic polynomial of order five.
  out.append(tuple(v[j]-v[4] for j in range(4)))
 return out
if __name__=='__main__':
 D={}
 for hidden in (False,True):
  obs=coefficients(ref,hidden=hidden)
  hits=[]
  for tag in alts:
   for b in (range(1) if hidden else range(5)):
    if coefficients(tag,b,hidden)==obs:hits.append([tag,b])
  print('hidden',hidden,'matches',len(hits),hits[:8])
  D[str(hidden)]=hits
 Path('leading.json').write_text(json.dumps(D))
