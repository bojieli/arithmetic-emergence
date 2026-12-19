import sys,itertools,csv
from pathlib import Path
import numpy as np
from scipy.integrate import simpson
sys.path.insert(0,'../../round1315/orientation')
from geometry import M,e,V,m0,m1,m2
root=Path('../../round1316/interference')
profiles=np.loadtxt(root/'profile.txt')
f=np.loadtxt(root/'params.txt')[:2]
mass=np.array([m0,m1]);B=.95
carriers=np.loadtxt(root/'carriers.txt').reshape(8,4,125)
bands=[(max(0,float(e[abs(e-l)<1e-9].mean())),V[:,abs(e-l)<1e-9]) for l in np.unique(e.round(10))]
def estimate(case,s,step):
 r,u,a,b=profiles[:2497:step].T.copy()
 r*=s;u/=s*s;a/=s*s;b/=s*s
 om=np.sqrt(mass**2-(mass**2-f**2)/s**2)
 z=carriers[case];p=z[0]+1j*z[1];q=z[2]+1j*z[3]
 pieces=[((0,0),1-u,np.ones(125)),((1,0),a/2,p),((-1,0),a/2,p.conj()),((0,1),b/2,q),((0,-1),b/2,q.conj())]
 terms={}
 for x,y,z in itertools.product(pieces,repeat=3):
  key=tuple(i+j+k for i,j,k in zip(x[0],y[0],z[0]))
  if om@key<=0:continue
  amp=x[1]*y[1]*z[1]
  v=.5*x[2]*(M@(y[2]*z[2]))
  terms.setdefault(key,[]).append((amp,v))
 out=[]
 for key,parts in terms.items():
  freq=om@key
  rad=np.stack([t[0] for t in parts]);angular=np.stack([t[1] for t in parts])
  for l,basis in bands:
   if freq*freq<=l+1e-14:continue
   k=np.sqrt((freq**2-l)/B)
   weights=simpson(rad*(r*r*np.sinc(k*r/np.pi)),x=r,axis=1)
   power=2*freq*k/B*np.linalg.norm(weights@(angular@basis))**2/125
   out.append(dict(case=case,scale=s,j=key[0],l=key[1],mass=np.sqrt(l),frequency=freq,power=power))
 return sorted(out,key=lambda x:-x['power'])
rows=[];totals=[]
for s in [1,1.125,1.25,1.5]:
 for case in range(8):
  a=estimate(case,s,1);b=estimate(case,s,2)
  rows+=a
  total=sum(x['power'] for x in a);coarse=sum(x['power'] for x in b)
  target=next(x['power'] for x in a if abs(x['mass']-m2)<1e-9 and x['j']==x['l']==1)
  if case==0:base=total
  if case==0 and s==1:assert abs(total/.0004206995496560473-1)<1e-8
  if case==3:assert target<1e-28
  first=a[0]
  totals.append(dict(case=case,scale=s,power=total,ratio=total/base,target=target,coarse=coarse,leading_mass=first['mass'],j=first['j'],l=first['l']))
  print(s,case,'total,ratio,target,leading combination, mass',f"{total:.6g} {total/base:.5g} {target:.4g}",first['j'],first['l'],round(float(first['mass']),6))
for name,data in [('channels',rows),('totals',totals)]:
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,data[0]);w.writeheader();w.writerows(data)
print('max quadrature change',max(abs(r['coarse']/r['power']-1) for r in totals))
