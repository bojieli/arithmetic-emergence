import sys,numpy as np
from pathlib import Path
sys.path.insert(0,'../../round796/causal')
sys.path.insert(0,'../../round810/local')
from run import V,run
from detector import ticks
def track(raw,ids,R):
 c=0.;out=[];z=(np.arange(raw.shape[2])-raw.shape[2]//2)*.5
 for t in ids:
  if R:
   lo=max(0,int(np.ceil((c-R)*2))+len(z)//2)
   hi=min(len(z),int(np.floor((c+R)*2))+len(z)//2+1)
   x=z[lo:hi]
   p=raw[t,:,lo:hi].astype(float).var(0)*np.clip((R-abs(x-c))/4,0,1)
   assert len(p)>0 and p.sum()>0
   c=p@x/p.sum()
  k=int(np.floor(c*2))+len(z)//2
  a=np.arange(k-2,k+4)
  assert a.min()>=0 and a.max()<len(z)
  q=(c-z[a])[:,None]
  mat=z[a,None]-z[a][None,:]
  np.fill_diagonal(mat,1.)
  weights=q.T/mat
  np.fill_diagonal(weights,1.)
  out.append(np.r_[c,weights.prod(1)@raw[t][:,a].T])
 return np.array(out)
def phase(a):return run(a@V,24)[0]
def evaluate(tag,m):
 f=Path(tag)/f'balanced_{m}_.02_0_240.txt'
 ref=(Path('../../round806/finest' if tag=='weak' else '../../round813/transfer/'+tag) if m=='0' else Path('../../round823/kicks')/tag)/f.name
 a=np.loadtxt(f)
 err=abs(a-np.loadtxt(ref)).max()
 print(tag,m,'control',err);assert err<1e-7
 from bank import open_bank;raw=open_bank(f.with_suffix('.npy'))
 assert raw.shape==(241,125,561)
 t=np.arange(241);s=slice(40,201)
 p=phase(a[:,2:127])
 w=np.polyfit(t[s],p[s],1)[0]
 rates=[w]
 for R in [24,40,1000,0]:
  b=track(raw,t,R)
  w=np.polyfit(t[s],phase(b[:,1:])[s],1)[0]
  print(tag,m,R,'max shift, rate',abs(b[:,0]-a[:,1]).max(),w)
  rates.append(w)
 rng=np.random.default_rng(839)
 for end in [200,240]:
  results=[]
  for rep in range(100):
   ids=np.unique(np.minimum(np.r_[0,np.cumsum(rng.integers(1,6,end))],end))
   b=track(raw,ids,24)
   j=ids.searchsorted(40)
   # register both clocks at the first retained frame at or beyond 40
   q=ticks(b[:,1:])[:,1];u=q[-1]-q[j];v=p[end]-p[ids[j]]
   results.append([abs(b[:,0]-a[ids,1]).max(),abs(u-v),abs(u-v)>=np.pi,np.floor(u/(2*np.pi))!=np.floor(v/(2*np.pi))])
  d=np.array(results);print(tag,m,end,'irregular max pos,phase slips counts',d[:,:2].max(0),d[:,2:].sum(0))
 return np.array(rates)
if __name__=='__main__':
 for tag in ['weak','mixed','pure']:
  r={}
  for m in ['0','.18','.32']:
   if (Path(tag)/f'balanced_{m}_.02_0_240.txt').exists():r[m]=evaluate(tag,m)
  if '0' in r:
   for m in r:
    if m=='0':continue
    ratio=r[m]/r['0']
    print(tag,m,'rate ratios',ratio,'differences',ratio-ratio[0])
