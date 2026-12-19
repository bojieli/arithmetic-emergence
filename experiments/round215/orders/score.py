import json,sys,math
from collections import Counter
m,q=map(int,sys.argv[1:])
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
 Xs=[[]for t in T[:-1]]
 for i in I:
  match=[rows[i][1:7].index(t[i])for t in T[:-1]]
  assert sorted(match)==list(range(6)) and set(match[:4])==set(range(4))
  assert all(match[a]==match[a+1]^1 for a in (0,2,4))
  for k in g[i]:assert all(rows[k][1+match[a]]==t[k] for a,t in enumerate(T[:-1]))
  for j,v in zip(Xs,match):j.append(rows[i][v+1])
 z=T[-1];r=out['order']
 assert r==m//math.gcd(m,q)
 zp=powers(z,r)
 assert zp[-1]==I and all(t[i]!=i for t in zp[1:-1]for i in I)
 x,X,y,Y=Xs[:4]
 A=signed(x,X);B=signed(y,Y)
 count=0
 for a in A:
  for b in B:
   pred=zp[a*b%r]
   assert all(B[-b][A[-a][B[b][A[a][i]]]]==pred[i] for i in I)
   count+=len(I)
 print('loops',count)
print('exact weak adjacency',len(I))
