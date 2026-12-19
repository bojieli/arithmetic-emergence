import csv, numpy as np
from pathlib import Path
from scipy.interpolate import PchipInterpolator,CubicSpline
src=Path('../../round1206/local')
rows=list(csv.DictReader((src/'rates.csv').open()))
ctrl=list(csv.DictReader(Path('../../round1203/tilt/pairs.csv').open()))
t=np.arange(481)/8
tau=t/np.sqrt(1.25)
i,j=np.where(tau[None,:]-tau[:,None]>=20)
assert len(i)==45753
out=[]
def rate(x):return 1e6*(x[j]-x[i])/(tau[j]-tau[i])
for row in rows:
 if row['K']!='1':continue
 h,A,W,b,r,case=[row[x] for x in ['h','A','W','edge','div','case']]
 g=round(-np.log2(float(h)))
 def phase(k,m,c):
  name=f'{g}_{A}_{m}_{b}_{r}_{k}_{c}_{W}.npz'
  with np.load(src/'data'/name) as dat:q=dat['q']
  assert np.array_equal(q[:,0],t)
  z=q[:,1]-1j*q[:,2]
  th=np.unwrap(np.angle(z));th-=th[0]
  assert abs(z).min()>.05*abs(z[0]) and np.all((np.diff(th)>0)&(np.diff(th)<np.pi))
  return th
 u,v={'both':(1,1),'moving':(0,1),'rigid':(0,0),'tilt2':(0,2)}[case]
 def age(k,interp):
  z=interp(phase(k,0,u),t,extrapolate=False)(phase(k,1,v))
  assert np.isfinite(z).all()
  return z
 x,y=[age(k,PchipInterpolator) for k in (1,2)]
 d=y-x
 z=rate(d);p=abs(z).argmax()
 alt=rate(age(2,CubicSpline)-age(1,CubicSpline))
 a,c=rate(x-tau),rate(y-tau)
 assert abs(max(abs(a))-abs(float(row['peak'])))<1e-7
 fail=(abs(a)>500)|(abs(c)>500)
 test=abs(z)>500
 out.append(dict(h=h,A=A,W=W,edge=b,div=r,case=case,first=max(abs(a)),second=max(abs(c)),peak=z[p],start=t[i[p]],end=t[j[p]],rms=np.linalg.norm(z)/np.sqrt(len(z)),badpair=test.sum(),badindividual=fail.sum(),badany=(test|fail).sum(),onlypair=(test&~fail).sum(),spline=max(abs(z-alt)),early=d[240]*1e6/tau[240],late=(d[-1]-d[240])*1e6/tau[240]))
 if case=='rigid' and (A,W,b,r)==('1','12','1','8'):
  e,=[a for a in ctrl if a['mode']=='2' and (a['h'],a['edge'],a['div'],a['quality'])==(h,'1','8','2')]
  print(h,'independent rigid residual',z[p]-float(e['peak']))
  assert abs(z[p]-float(e['peak']))<.01
assert len(out)==60
with open('pairs.csv','w') as f:
 writer=csv.DictWriter(f,fieldnames=out[0])
 writer.writeheader();writer.writerows(out)
for e in out:
 if e['h']=='0.125':continue
 print(e['h'],e['A'],e['W'],e['case'],*[round(e[k],2) for k in ['first','second','peak','badpair','badindividual','onlypair','spline']])
