import numpy as np
from pathlib import Path
from scipy.interpolate import PchipInterpolator
import csv
def load(n,mode):
 path=Path('../../round1107/strain/compact' if n in ('ax2','ax3','amp2','iso2','iso3') else '../../round1103/moving/compact')
 d=np.load(path/(n+'.npz'));w=d['nominal']
 q=w[:,0]+1j*w[:,1]
 p=-np.unwrap(np.angle(q));p-=p[0]
 assert np.all(np.diff(p)>0)
 r=1+w[:,4]
 rho=[np.ones(len(r)),r,np.sqrt(r*r+2*abs(q)**2)][mode]
 assert min(rho)>.5
 s=np.r_[0,np.cumsum(.5*(rho[1:]+rho[:-1]))]*np.sqrt(1-d['params'][3]**2)
 return p,s
def compare(r,m,mode):
 p,t=load(r,mode);q,s=load(m,mode)
 inv=PchipInterpolator(p,t,extrapolate=False)(q)
 assert np.isfinite(inv).all()
 def rate(i,j):return 1e6*((inv[j]-inv[i])/(s[j]-s[i])-1)
 def nest(p,t,q,s):
  a=np.searchsorted(p,q,'right')-1;b=np.searchsorted(p,q)
  end=np.searchsorted(b,len(p))
  lo=np.searchsorted(s,s+1000.)
  j=np.searchsorted(b,np.searchsorted(t,t[a]+1000.))
  best=(-1.,)
  for i in range(2000,end):
   if a[i]<2000:continue
   k=max(j[i],lo[i])
   if k>=end:break
   A=t[b[k:end]]-t[a[i]]
   B=s[k:end]-s[i]
   ratio=(B-A)/(A+B)
   z=ratio.argmax()
   best=max(best,(float(1e6*ratio[z]),a[i],b[k+z],i,k+z))
  return best
 first=np.searchsorted(s,s+1000.)
 worst=(-1.,)
 for i in range(2000,len(s)):
  j=first[i]
  if j>=len(s):break
  vals=rate(i,slice(j,None))
  k=np.argmax(abs(vals))
  worst=max(worst,(abs(float(vals[k])),i,j+k))
 A=nest(p,t,q,s);B=nest(q,s,p,t)
 return [m,mode,rate(2000,8000),rate(2000,5000),rate(5000,8000),*worst,'rest' if A>=B else 'moving',*max(A,B)]
if __name__=='__main__':
 with open('measure.csv','w') as f:
  w=csv.writer(f);w.writerow('name mode whole first second worst start end outer lower a b i j'.split())
  for r,m in [('rest','moving'),('timer','timem'),('finer','finem'),('wider','widem'),('symr','symm'),('tr','tm'),('rest','match'),('wider','widematch'),('timer','timematch'),('tr','tmatch'),('symr','amp2'),('symr','ax2'),('symr','iso2'),('tr','ax3'),('tr','iso3'),('freer','freem')]:
   rows=[compare(r,m,k) for k in range(3)]
   w.writerows(rows)
   print(m,*[tuple(round(a[j],1) for j in [2,5,9]) for a in rows],flush=True)
