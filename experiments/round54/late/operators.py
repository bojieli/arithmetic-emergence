from collections import defaultdict,Counter
from math import log,fsum
import json
from pathlib import Path
def advance(old,u,mode,t):
 v=defaultdict(float,{i:-x for i,x in old.items()})
 twist=mode!='flat' and (mode!='switch' or t==0)
 for (x,y,w,z),f in u.items():
  if not f:continue
  a=(x,y,w,z)
  v[a]+=f*(1.96+(.004*log(f*f) if mode!='linear' else 0))
  for l,k in ((5,0 if mode=='original' else .04),(1,0 if mode=='long' else .04 if mode=='original' else .01)):
   if not k:continue
   v[a]-=6*k*f
   for d in (-l,l):
    v[x+d,y,w,z]+=k*f
    v[x,y+d,w,(z+d*x*twist)%5]+=k*f
    v[x,y,w+d,z]+=k*f
 return v
def add(a,b):
 v=defaultdict(float,a)
 for i,f in b.items():v[i]+=f
 return v
def force(x):return .004*x*log(x*x) if x else 0
def read(A,D,B,E,mode,full):
 # D and E are the two fields just before first possible nonlinear interaction
 overlap=D.keys()&E.keys()
 signal=0 if mode=='linear' else fsum(force(D[i]+E[i])-force(D[i])-force(E[i]) for i in overlap)
 if full:
  combined=advance(add(A,B),add(D,E),mode,2)
  solo=advance(A,D,mode,2);probe=advance(B,E,mode,2)
  resid=fsum([*combined.values(),*(-x for x in solo.values()),*(-x for x in probe.values())])
  assert abs(signal-resid)<1e-12
 return signal
