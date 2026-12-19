# Scorer for the R408 convergence study. Re-uses the R395 score.py definitions (check, history windows/phase columns)
# unchanged, adds: window start parameter, constant-speed ratio error, metadata L from json or directory name.
import sys,json,numpy as np
from pathlib import Path
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
J=82   # local energy centre, radius 40 (R392/R395 primary)
def rate(a,t,s0):return np.polyfit(t[s0:],a[s0:],1)[0]
def center(a,j):return a[:,j] if j else a[:,63]/a[:,11]
def check(a,j):  # identical to R395 score.py
 start=j+3 if j else 65
 A=a[:,31]
 width=np.sqrt(a[:,42]/A-((a[:,58:61]/A[:,None])**2).sum(1))
 ok=(width[-1]/width[0]<1.5 and a[-1,start+3]/a[0,11]>.8 and max(abs(np.diff(center(a,j))))<1 and max(abs(np.diff(center(a,0))))<1)
 return ok and (not j or max(abs(a[:,j+1]))<1.e-4)
def phases(a,j,k):
 u=a[:,k]+1j*a[:,k+1]
 phi=-np.unwrap(np.angle(u))
 bad=min(abs(u))<1e-6*abs(u[0]) or max(abs(np.diff(phi)))>=3
 return phi,bad
def measure(a,b,j=J,s0=None,sm=31):
 n=len(a);t=np.arange(n)
 if s0 is None:s0=(n-1)//2
 k=j+7
 v=center(a,j)
 out={}
 vlate=rate(v,t,s0);out['v']=vlate
 x=np.diff(savgol_filter(v,sm,2))
 if max(abs(x))>=1:return None
 tau=np.r_[0,np.cumsum(np.sqrt(1-x*x))]
 res=[];simple=[]
 for col in [k,k+2,k+4]:
  y,by=phases(a,j,col);p,bp=phases(b,j,col)
  if by or bp:return None
  ry=rate(y,t,s0);rp=rate(p,t,s0)
  res.append(rate(y-CubicSpline(t,p)(tau),t,s0)/rp)
  simple.append(ry/rp-np.sqrt(1-vlate**2))
 out['main']=res[0];out['hist_min']=min(res);out['hist_max']=max(res)
 out['simple']=simple[0];out['simple_min']=min(simple);out['simple_max']=max(simple)
 out['ratio']=simple[0]+np.sqrt(1-vlate**2)
 return out
def load(d):
 rows=[]
 for p in sorted(Path(d).glob('*.json')):
  m=json.loads(p.read_text())
  if 'args' not in m or not m['target']:continue
  stem=p.stem
  if not p.with_suffix('.dat').exists():continue
  rp=p.with_name(stem.split('_v')[0]+'_v0_0.json')
  if not rp.exists() or not rp.with_suffix('.dat').exists():continue
  rows.append((p,m,rp))
 return rows
def classify(dirname,m):
 args=m['args'];N=args[0]
 if 'L' in m:L=m['L']
 elif 'local395' in dirname:L=N       # old solver, spacing 1
 else:L=540
 return N,L
def score_dir(d,s0s=(None,),wanted=None):
 out=[]
 for p,m,rp in load(d):
  a=np.loadtxt(p.with_suffix('.dat'));b=np.loadtxt(rp.with_suffix('.dat'))
  if a.shape[1]<122 or a.shape[0]!=b.shape[0]:continue
  N,L=classify(str(d),m);args=m['args']
  sp=int(p.stem.split('_s')[1][0])
  ok=int(check(a,J) and check(b,J))
  for s0 in s0s:
   r=measure(a,b,J,s0)
   if r is None:continue
   rec=dict(name=p.stem,dir=Path(d).name,species=sp,N=N,L=L,h=L/N,dt=args[2],T=args[3],amp=args[7],k=args[12],target=m['target'],
            matched=int(abs(m['speed']-m['target'])<2e-5),valid=ok,s0=(s0 if s0 is not None else (a.shape[0]-1)//2),**r)
   out.append(rec)
 return out
if __name__=='__main__':
 import csv
 rows=[]
 for d in sys.argv[2:]:rows+=score_dir(d,s0s=(None,315))
 keys=list(rows[0].keys())
 with open(sys.argv[1],'w') as f:
  w=csv.DictWriter(f,keys);w.writeheader();w.writerows(rows)
 print(len(rows))
