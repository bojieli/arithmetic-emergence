"""Finite distinguishability assumptions explicit. Fully labeled coordinates and counters."""
from pathlib import Path
from math import gcd,log2
import json
def indexed_classes(m,s):
 assert s>=3
 groups={}
 for q in range(m):
  n1,n2=gcd(m,q*s),gcd(m,q*s*s)
  # Invariant coordinate c=z−qx(y−b) modulo n2 with b=y modulo s.
  # Read the +Y projected row for x=1, y=0 and c=0, using lifts x=1+si.
  row=sorted({(q*(1+s*i))%n2 for i in range(m)})
  assert row==list(range(q%n1,n2,n1))
  groups.setdefault((n2,tuple(row)),[]).append(q)
 return list(groups.values())
def main():
 cases=[]
 for m in range(2,41):
  for s in range(3,10):
   groups=indexed_classes(m,s)
   lost=sum(len(group)*log2(len(group))/m for group in groups)
   for q in range(m):
    for j in (1,2):
     M=gcd(m,q*s**j)
     D=M//gcd(M,q)
     assert D==gcd(s**j,m//gcd(m,q))
     assert len({(q*k)%M for k in range(m)})==D
   cases.append(dict(m=m,s=s,classes=groups,lost=lost,bits=log2(m)-lost))
 print(next(r for r in cases if (r['m'],r['s'])==(25,5)))
 Path('info.json').write_text(json.dumps(cases,separators=(',',':'))+'\n')
if __name__=='__main__':main()
