import json
from pathlib import Path
from collections import Counter
rows=sorted(list(map(int,l.split()))for l in open('key.txt'))
truth=[list(x) for x in zip(*rows)]
I=truth[0];g=json.load(open('weak.json'))
assert all(sorted(r[1:-1])==s for r,s in zip(rows,g))
out=json.load(open('inference.json'))
def powers(t,n):
 L=[I]
 for _ in range(n):L.append([t[j]for j in L[-1]])
 return L
def signed(t,u):
 return dict(list(enumerate(powers(t,8)))+[(-i,l) for i,l in enumerate(powers(u,8))])
if out['decision']=='central':
 T=json.load(open('moves.json'))
 match=[truth[1:7].index(t)for t in T[:-1]]
 assert sorted(match)==list(range(6)) and set(match[:4])==set(range(4))
 z=T[-1];m=out['order']
 assert m==5
 zp=powers(z,m)
 assert zp[-1]==I and all(u!=i for i,u in enumerate(z))
 print('axes',match,'counter step',powers(truth[-1],m).index(z))
 x,X,y,Y=[truth[k+1] for k in match[:4]]
 A=signed(x,X);B=signed(y,Y)
 count=0
 for a in A:
  for b in B:
   pred=zp[a*b%m]
   if not all(B[-b][A[-a][B[b][A[a][i]]]]==pred[i] for i in I):raise ValueError((a,b))
   count+=len(I)
 print('loops',count)
print('exact weak adjacency',len(I))
