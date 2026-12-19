"""Finite torus holonomy count, tested by graph traversal in exact residues."""
import math,json,random,itertools
from collections import Counter
from pathlib import Path
from math import gcd
def predicted(m,q,r,s,X,Y):
 n=m//gcd(m,r*q)
 a,b=gcd(s,X),gcd(s,Y)
 if a!=X and s*a%n:return 0
 D=n//gcd(n,s*(Y//b))
 return b*((a-1)//D+1)
def walk(m,q,r,s,X,Y):
 phase=[None]*(X*Y)
 total=0
 for root in range(X*Y):
  if phase[root]!=None:continue
  pending=[root]
  phase[root]=0
  ok=True
  while pending:
   j=pending.pop()
   x,y=divmod(j,Y)
   for i,h in [(((x+s)%X)*Y+y,0),(x*Y+(y+s)%Y,r*q*s*x)]:
    z=(phase[j]-h)%m
    if phase[i]==None:
     pending.append(i);phase[i]=z
    elif phase[i]!=z:ok=False
  total+=int(ok)
 return total
def cases():
 for m,q,s,X,Y in [(25,1,5,50,50),(25,1,5,50,40),(25,1,5,40,50),(9,1,5,50,40),
                   (9,1,3,18,24),(25,6,5,50,40),(25,5,5,50,40),(12,1,6,12,16),(9,-1,5,5,10)]:
  for r in range(m):yield (m,q,r,s,X,Y),'anchor'
 rng=random.Random(123019)
 for m in range(2,41):
  for r in range(m):
   for q in [0,1,-1,2,3,5]:
    for s in range(1,10):yield (m,q,r,s,rng.randint(2,17),rng.randint(2,19)),'random'
    for s in [3,5,6]:
     yield (m,q,r,s,m,rng.choice([9,10,16,25])),'periodic'
def main():
 counts=Counter();examples=[];anchors=[]
 for (m,q,r,s,X,Y),kind in cases():
  k=predicted(m,q,r,s,X,Y)
  z=walk(m,q,r,s,X,Y)
  assert k==z,(m,q,r,s,X,Y,k,z)
  a,b=gcd(X,s),gcd(Y,s)
  compatible=not (r*q*s*s)%m
  seam=(q*X)%m==0
  if seam:assert compatible==bool(k)
  status='full' if k==a*b else 'partial' if k else 'none'
  counts[kind]+=1;counts[status]+=1
  counts['homogeneous' if seam else 'seam']+=1
  if bool(k)!=compatible:
   counts['exception']+=1
   if len(examples)<8:examples.append([m,q,r,s,X,Y,k])
  if kind=='anchor':anchors.append([m,q,r,s,X,Y,k])
 print(counts)
 print(examples)
 Path('finite.json').write_text(json.dumps(dict(counts=counts,exceptions=examples,anchors=anchors),indent=1)+'\n')
if __name__=='__main__':main()
