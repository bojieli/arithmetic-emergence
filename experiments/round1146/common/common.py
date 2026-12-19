import numpy as np,sys,subprocess
from pathlib import Path
from functools import lru_cache
from scipy.interpolate import PchipInterpolator
cases={'joint':['rest','axial','wide'],'slow':['rest','axial'],'fast':['rest','wide'],'centroid':['r_direct','m_direct'],'causal':['r_causal','m_causal']}
def phase(q):
 p=-np.unwrap(np.angle(q));p-=p[0]
 assert (np.diff(p)>0).all()
 return p
@lru_cache(None)
def raw(name):
 if '_' in name:
  group,kind=name.split('_')
  tag='rest' if group=='r' else 'wide'
  d=np.load('../../round1143/recenter/readings/base'+tag+'.npz')
  z=d[kind];n=7987 if kind=='causal' else 8001
  return phase(d[kind+'q'])[:n],np.r_[0,np.cumsum(np.sqrt(1-np.diff(z)**2))][:n]
 tag=name.split(':')[-1]
 if name.startswith('time:'):folder='../../round1140/wide/compact'
 elif name.startswith('space:'):folder='../../round1138/spatial/compact'
 elif tag=='wide':folder='../../round1132/speed/compact'
 else:folder='../../round1128/width/compact'
 x=np.load(folder+'/'+tag+'-modes.npz')['nominal']
 v={'rest':0.,'axial':.3,'wide':.5}[tag]
 return phase(x[:,5]+1j*x[:,6]),np.sqrt(1-v*v)*np.arange(len(x))
def get(name):return tuple(a[2000:] for a in raw(name))
def bound(y,t):
 j=np.searchsorted(t,t-1000,'right')-1;z=np.flatnonzero(j>=0)
 def gap(eps):
  return max(np.max(d[z]-np.minimum.accumulate(d)[j[z]]) for d in [s*(y-t)-eps*1e-6*t for s in [-1,1]])
 l=0.;h=5000.
 while gap(h)>0:h*=2
 for _ in range(35):
  mid=(l+h)/2
  if gap(mid)>0:l=mid
  else:h=mid
 return h
def summarize(lines,N,knots,series,names,ppm,key):
 edges=list(reversed([tuple(map(int,s.split()[:2])) for s in lines.splitlines()]))
 j=next(i for i,(a,b) in enumerate(edges) if a<N)
 edges=edges[j:]+edges[:j]
 assert all(u[1]==v[0] for u,v in zip(edges,edges[1:]+edges[:1]))
 entries={j:[] for j in set(a for a,b in edges if a<N)}
 for label,(p,t) in zip(names,series):
  for k in entries:
   z=p.searchsorted(knots[k])
   if z<len(p) and p[z]==knots[k]:entries[k].append((label,z+2000,t[z]))
 pairs=[];begin=edges[0][0];nxt=None
 for a,b in edges:
  if b>=N:continue
  if a<N:
   pairs.append(('order' if b<a else 'rate',entries[begin][0],entries[b][0]))
  else:
   shared=[(m,n) for m in entries[begin] for n in entries[b] if m[0]==n[0]]
   assert len(shared)==1
   m,n=shared[0]
   pairs.append(('duration',m,n))
  begin=b
 text=''.join(f'{k} {u[0]} {u[1]} {v[0]} {v[1]}\n' for k,u,v in pairs)
 Path(key+'.cycle').write_text(text)
def solve(names,ppm,key,limited=False):
 series=[get(tag) for tag in names]
 knots=np.unique(np.concatenate([p for p,t in series]))
 ref=np.interp(knots,*series[0])
 for end in (0,-1):
  x,y=series[0];mask=knots<x[0] if end==0 else knots>x[-1]
  ref[mask]=y[end]+1.7*(knots[mask]-x[end])
 N=len(knots)
 assert np.min(np.diff(ref))>=0
 count=N
 arcs=[];labels=[]
 def edge(a,b,w,name):
  arcs.append((a,b,w));labels.append(name)
 for j in range(1,N):
  dx=knots[j]-knots[j-1]
  edge(j,j-1,ref[j]-ref[j-1]-(1.25*dx if limited else 0.),'order')
  if limited:edge(j-1,j,ref[j-1]-ref[j]+2.25*dx,'rate')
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
   first=np.searchsorted(s,i)
   if first<T:edge(count+T+first,k[i],L*t[i]-age[i],tag)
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
  summarize(lines,N,knots,series,names,ppm,key)
  print(key,r,len(cyc),sorted(set(l for v,l in vals)),flush=True)
  return False
 y=np.fromstring(lines,sep=' ')[:N]+ref
 y=np.maximum.accumulate(y)
 err=[bound(y[np.searchsorted(knots,p)],t)-ppm for p,t in series]
 assert min(np.diff(y))>-1e-8 and max(err)<1e-5
 np.savez_compressed(key+'.npz',x=knots,y=y-y[0])
 print(key,r,'max violation',max(err),'min slope',np.min(np.diff(y)/np.diff(knots)),flush=True)
 return True
def search(label,names,limit=False):
 prefix='tables/'+label+('-s' if limit else '-f')
 l=0;h=500
 if not solve(names,h,prefix+str(h),limit):
  l=h;h=1000
  while not solve(names,h,prefix+str(h),limit):l=h;h*=2
 while h-l>1:
  mid=(l+h)//2
  if solve(names,mid,prefix+str(mid),limit):h=mid
  else:l=mid
 print('bracket',label,limit,l,h,flush=True)
 Path(prefix+'.bracket').write_text(f'{l} {h}\n')
if __name__=='__main__':
 Path('tables').mkdir(exist_ok=True)
 for name in sys.argv[1:]:
  search(name,cases[name])
  if name=='joint':search(name,cases[name],True)
