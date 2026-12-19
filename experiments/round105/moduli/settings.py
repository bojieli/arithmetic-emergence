"""Odd-modulus trajectory and direct-contact tests."""
from pathlib import Path
import json,random,subprocess,tempfile,cmath,math
from array import array
from collections import defaultdict
def setup(p,a,b,q,mask=7,B=1):
 # Depend only on the launch settings. No product or phase result is used.
 rng=random.Random(105041+10000*p+100*a+b)
 alpha=math.tau*rng.random()
 beta=math.tau*rng.random()
 L=12*(5*p-2)
 return p,a,b,q,mask,B,alpha,beta,rng.randrange(p*L)
def params(p,b):
 m=3*p-1
 g=5*p-2
 L=12*g
 s=next(n for n in range(1,p+1) if 2*n%p==b)
 return m,g,L,s,[1,1+4*g,1-4*g]
def jobs():
 for p in [3,5,7]:
  for q in ([1,-1] if p<7 else [1]):
   for a in range(p):
    for b in range(p):yield setup(p,a,b,q)
  for b in range(p):
   yield setup(p,0,b,1,0)
   yield setup(p,b,0,1,7,0)
  for mask in [1,2,3,4,5,6]:
   for b in [2,0]:yield setup(p,p-1,b,1,mask)
 for a,b in [(3,3),(3,6),(6,6),(8,8),(2,1),(4,0),(4,7)]:
  yield setup(9,a,b,1)
def contact_jobs():
 for p in range(3,26,2):
  for q in [1,-1,0]:
   for a in range(p):
    for b in range(p):yield setup(p,a,b,q)
 for p in [33,35,37]:yield setup(p,1,0,1)
def submit(exe,records):
 data=''.join(' '.join(map(str,r))+'\n' for r in records)
 return array('d',subprocess.check_output([exe],input=data.encode()))

