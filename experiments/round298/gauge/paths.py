from itertools import permutations,combinations
from collections import defaultdict,Counter
from math import gcd
from fractions import Fraction as F
import json
from pathlib import Path
perms=list(permutations(range(5)))
def affine(f):return len({(f[(i+1)%5]-f[i])%5 for i in range(5)})==1
def hist(f):
 H={}
 for a in range(16):
  for b in range(16):
   if not a and not b:H[a,b]=(1,0,0,0,0);continue
   h=[0]*5
   if a:h=list(H[a-1,b])
   if b:
    for j,k in enumerate(H[a,b-1]):h[(j+f[a%5])%5]+=k
   H[a,b]=tuple(h)
 return H
def closed(f):
 v={(0,0,0):1};r=[]
 for n in range(1,9):
  new=defaultdict(int)
  for (x,y,z),k in v.items():
   for sign in (-1,1):
    new[x+sign,y,z]+=k
    new[x,y+sign,(z+sign*f[x%5])%5]+=k
  v=new;r.append(v.get((0,0,0),0))
 return r
def twist():
 count=0;false=0
 for m in range(3,26,2):
  for u,v in combinations(range(m),2):
   hidden=set(range(m))-{u,v}
   while True:
    old=len(hidden)
    for z in list(hidden):
     for h in (u,v):
      if (2*h-z)%m not in hidden:
       hidden.remove(z);break
    if len(hidden)==old:break
   ok=gcd(v-u,m)==1
   assert (not hidden)==ok
   if not ok:
    g=gcd(v-u,m)
    assert ((v-u)*(m//g))%m==0 and 2*m//g<m
    false+=1
   count+=1
 return count,false
if __name__=='__main__':
 ref=hist(perms[0]);checks=0
 data={};tot=Counter()
 for f in perms:
  vals=[]
  for x in range(5):
   h=f[x:]+f[:x]
   d=hist(h)
   assert all(sorted(v)==sorted(ref[q]) for q,v in d.items())
   checks+=len(d)
   vals.append(closed(h))
  data[''.join(map(str,f))]=vals
  tot[affine(f),sum(row[-1] for row in vals)]+=1
 print('hist',checks,'twist',twist())
 print('global',tot)
 print('local',Counter(tuple(v) for rows in data.values() for v in rows))
 print('flat',closed((1,)*5))
 Path('counts.json').write_text(json.dumps(data))
