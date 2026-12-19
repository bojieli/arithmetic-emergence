import numpy as np
from pathlib import Path
import subprocess
from io import StringIO
from collections import defaultdict
from scipy.interpolate import PchipInterpolator
cases=[['symr','amp2','iso2','ax2','symm'],['tr','tmatch','iso3','ax3','tm']]
def get(tag):
 path=Path('../../round1107/strain/compact' if tag[-1].isdigit() else '../../round1103/moving/compact')
 d=np.load(path/(tag+'.npz'))
 v=d['params'][3]
 q=d['nominal']
 p=-np.unwrap(np.arctan2(q[:,1],q[:,0]));p-=p[0]
 assert (np.diff(p)>0).all()
 return p[2000:],np.arange(2000,8001)*np.sqrt(1-v*v)
def extrema(y,t):
 j=np.searchsorted(t,t-1000,'right')-1
 z=np.where(j>=0)[0]
 return max(np.max((s*(y-t))[z]-np.minimum.accumulate(s*(y-t))[j[z]]) for s in [-1,1])
def check(y,t,ppm):
 j=np.searchsorted(t,t-1000,'right')-1
 z=np.where(j>=0)[0]
 return max(np.max(d[z]-np.minimum.accumulate(d)[j[z]]) for d in [s*(y-t)-ppm*1e-6*t for s in [-1,1]])
def solve(names,ppm,key,limited=False):
 series=[get(tag) for tag in names]
 knots=np.unique(np.concatenate([p for p,t in series]))
 ref=np.interp(knots,*series[0])
 for end in (0,-1):
  x,y=series[0];mask=knots<x[0] if end==0 else knots>x[-1]
  ref[mask]=y[end]+2.45*(knots[mask]-x[end])
 N=len(knots)
 assert np.min(np.diff(ref))>=0
 count=N
 arcs=[];labels=[]
 def edge(a,b,w,name):
  arcs.append((a,b,w));labels.append(name)
 for j in range(1,N):
  dx=knots[j]-knots[j-1]
  edge(j,j-1,ref[j]-ref[j-1]-(2*dx if limited else 0.),'order')
  if limited:edge(j-1,j,ref[j-1]-ref[j]+3*dx,'rate')
 U=1+ppm*1e-6;L=1-ppm*1e-6
 for tag,(p,t) in zip(names,series):
  k=np.searchsorted(knots,p);age=ref[k];T=len(p)
  s=np.searchsorted(t,t-1000,'right')-1
  for i in range(T):
   edge(k[i],count+i,age[i]-U*t[i],tag)
   edge(k[i],count+T+i,age[i]-L*t[i],tag)
   if i+1<T:
    edge(count+i,count+i+1,0,tag)
    edge(count+T+i+1,count+T+i,0,tag)
   if s[i]>=0:
    edge(count+s[i],k[i],U*t[i]-age[i],tag)
    edge(count+T+i,k[s[i]],L*t[s[i]]-age[s[i]],tag)
  count+=2*T
 data=f'{count} {len(arcs)}\n'+''.join(f'{a} {b} {w}\n' for a,b,w in arcs)
 out=subprocess.check_output(['./solve'],input=data,text=True)
 r,lines=out.split('\n',1)
 if r.startswith('cycle'):
  W={(a,b):(v,l) for (a,b,v),l in zip(arcs,labels)}
  cyc=[line.split() for line in lines.strip().splitlines()]
  assert all(int(row[0])==int(nxt[1]) for row,nxt in zip(cyc,cyc[1:]+cyc[:1]))
  vals=[W[int(a),int(b)] for a,b,v in cyc]
  assert sum(v for v,n in vals)<-1e-8
  Path(key+'.txt').write_text(out)
  print(key,r,len(cyc),sorted(set(l for v,l in vals)),flush=True)
  return False
 y=np.fromstring(lines,sep=' ')[:N]+ref
 y=np.maximum.accumulate(y)
 err=[check(y[np.searchsorted(knots,p)],t,ppm) for p,t in series]
 assert min(np.diff(y))>-1e-8 and max(err)<1e-8
 np.savez_compressed(key+'.npz',x=knots,y=y-y[0])
 print(key,r,'max violation',max(err),'min slope',np.min(np.diff(y)/np.diff(knots)),flush=True)
 return True
if __name__=='__main__':
 for tags in cases:
  for ppm in [100,250,500]:
   solve(tags[:-1],ppm,tags[0]+str(ppm))
  solve(tags,500,tags[0]+'all')
