from pathlib import Path
import sys,csv
import numpy as np
sys.path.insert(0,'../../round870/drift')
from study import spec,slope,periods
def coef(t,x,p,K=2,taper=False):
 u=t-t.mean()
 o=2*np.pi*u/p
 A=[np.ones(len(t)),u]
 for k in range(1,K+1):A.extend([np.cos(k*o),np.sin(k*o)])
 A=np.array(A).T
 w=np.sqrt(np.hanning(len(t))) if taper else np.ones_like(t)
 B=np.linalg.lstsq(A*w[:,None],x*w,rcond=None)[0]
 return B[0],B[1],B[2]-1j*B[3],np.std(x-A@B)
def beta(s,p):
 q=2*np.pi*60*s/p
 # FT of normalized nonnegative shape = 120s box convolved with width-60s beta(3,3).
 z,w=np.polynomial.legendre.leggauss(56)
 a=(z+1)/2
 return np.sinc(q/np.pi)*np.sum(w*15*(a*(1-a))**2*np.cos(q*(a-.5)))
def row(q,tag,s,h,dt,T,l,k):
 I=slice(int(l),int(k)+1)
 t=np.arange(int(l),int(k)+1)
 z,y,r,d,ph,D=[q[n][I] for n in ('z','dz','r','dr','phase','dphase')]
 p=periods[tag]
 om=slope(t,ph)
 o,dw=spec(t,z,y,om,2*np.pi/p*.3)
 a,b,c,noise=coef(t,D*1e6/om,p)
 r0,r1,R,_=coef(t,r,p)
 d0,d1,S,_=coef(t,d,p)
 center=t.mean();end=270+180*s
 trel=center-end
 area=.37986*s
 delta=a-b*trel
 return dict(tag=tag,s=s,h=h,dt=dt,T=T,start=l,stop=k,breaths=180*s/p,edge=60*s/p,area=area,wi=o,peak_ppm=dw*1e6/o,trend=b,slope=slope(t,D)*1e6/om,ring=abs(c),residual=noise,center=a,phase_end=delta,phaserad=delta*om*1e-6,gain=(S/R).real,lag=(S/R).imag,amplitude=abs(S),impact=max(q['impact'][I]),amplitude_ref=r0,ring_over_area=abs(c)/area,phase_over_area=delta/area,drift_over_area=dw*1e6/o/area,form=s*abs(beta(s,p)),rms=np.mean((D*1e6/om)**2)**.5)
def read():
 rows=[]
 for f in sorted(Path('.').glob('*_*.npz')):
  tag,s,h,dt,T=f.stem.split('_')
  s=float(s);dt=float(dt);h=float(h);T=int(T)
  U=int(270+180*s+120)
  q=np.load(f)
  for key,l,k in [('main',U,U+5400),('common',6300,11700),('short',U,U+3600),('late',U+1200,U+5400)]:
   if k>T or l<U:continue
   rows.append(dict(window=key,**row(q,tag,s,h,dt,T,l,k)))
 return sorted(rows,key=lambda r:(r['tag'],r['h'],r['dt'],r['s'],r['window']))
if __name__=='__main__':
 rows=read()
 if rows:
  with open('score.csv','w') as f:
   w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
  cols=['s','breaths','peak_ppm','trend','phase_end','ring','residual','ring_over_area','phase_over_area','drift_over_area','gain','lag','form','impact']
  print('tag h dt',' '.join(cols))
  for q in rows:
   if q['window']=='main':print(q['tag'],q['h'],q['dt'],*[f'{q[k]:.5g}' for k in cols])
