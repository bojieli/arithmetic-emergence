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
rows={}
for mode in ('original','revised','flat','long','linear','delayed','switch'):
 stats=Counter();peaks=[];hits=0;tested=0
 for o in range(5):
  for b in range(-2,3):
   Bset=[]
   for k in range(5):
    B={(x,b,3-abs(b) if b else 1,k):1. for x in range(o-2,o+3)} if mode!='delayed' else {}
    Bset.append((B,advance({},B,mode,1)) if b else ({},B))
   for s in range(5):
    indices=[]
    for a in (0,-2,-1,1,2):
     A={(o+a,0,0,s):1.}
     D=advance({},A,mode,0)
     if b:A,D=D,advance(A,D,mode,1)
     sig=[read(A,D,B,E,mode,o==s==0) for B,E in Bset]
     rank=sorted(range(5),key=lambda i:-sig[i])
     idx=rank[0] if sig[rank[0]]-sig[rank[1]]>1e-12 else None
     indices.append(idx)
     if mode in ('original','revised'):
      assert idx==(s+(o+a)*b)%5
     peaks.append(max(sig))
     if idx is None or indices[0] is None:stats['abstain']+=1
     elif (idx-indices[0]-a*b)%5:stats['wrong']+=1
     else:stats['correct']+=1
     if a and b:
      tested+=1;hits+=int(idx!=None and indices[0]!=None and (idx-indices[0]-a*b)%5==0)
 rows[mode]=dict(stats=stats,nonzero=[hits,tested],peak_range=[min(peaks),max(peaks)])
 print(mode,rows[mode])
Path('results.json').write_text(json.dumps(rows,indent=2))
