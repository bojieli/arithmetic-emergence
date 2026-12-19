import csv,hashlib,sys
import numpy as np
from pathlib import Path
root=Path('../../round1377/shape')
refs={(float(r['beta']),float(r['e']),float(r['h'])):float(r['signal']) for r in csv.DictReader(open('../../round1485/quadrature/summary.csv')) if r['mode']=='0' and r['L']=='8'}
old={}
for line in (root/'raw.sha256').read_text().splitlines():
 digest,name=line.split()
 f=root/name
 L,h,dt,e,m,seed,pct=map(float,f.stem.split('_'))
 if L==8 and m==0:
  assert hashlib.sha256(f.read_bytes()).hexdigest()==digest
  old[pct,e,h]=np.fromfile(f,dtype='<f8').reshape(9601,29)
mass=np.array([.4156269377774534,.3594356706798569])
peak=lambda x:float(abs(x).max())
def project(a):
 b=a[:,5:].reshape(len(a),-1,8)
 return b[:,:,0:4:2]+1j*b[:,:,1:4:2]-1j*(b[:,:,4:8:2]+1j*b[:,:,5:8:2])/mass
def ages(z):
 steps=np.angle(z[1:]*z[:-1].conj())
 ok=bool(steps.min()>0 and steps.max()<np.pi and (abs(z)/abs(z[:1])).min()>.05)
 p=np.unwrap(np.angle(z),axis=0)
 return (p[2400:]-p[2400])*1200/(p[2400]-p[0]),ok
def worst(d):
 return max(peak(d),peak(d[...,0]-d[...,1]))
def trio(a):return np.column_stack([a,a[:,0]-a[:,1]])
def signals(z):
 p=np.unwrap(np.angle(z),axis=0)
 age,ok=ages(z)
 return p[2400:]-p[2400],(p[2400]-p[0])/1200,age,ok
def analyze(S,R,D,N):
 (ps,rs,s,_),(pr,rr,r,_),(pd,rd,d,_),(pn,rn,n,_)=map(signals,[S,R,D,N])
 p=pr+pd-ps;v=rr+rd-rs
 assert (v>0).all()
 t=trio(n-r-d+s)
 q=trio(p/v-r-d+s)
 later=trio((pn-p)/v);cal=trio(pn*(1/rn-1/v))
 reverse=trio((pn-p)/rn);early=trio(p*(1/rn-1/v))
 checks.extend([peak(t-q-later-cal),peak(t-q-reverse-early)])
 i,j=np.unravel_index(abs(t).argmax(),t.shape)
 return dict(normalized=worst(n-s),radial=worst(r-s),angular=worst(d-s),residual=peak(t)/worst(n-s),time=1200+i*.5,component=j,signed=t[i,j],phase=later[i,j],calibration=cal[i,j],quotient=q[i,j],reversePhase=reverse[i,j],reverseCal=early[i,j],phasePeak=peak(later),calPeak=peak(cal),quotientRatio=peak(q)/peak(t),precal=peak(t-q)/worst(n-s))
parent=Path('../../round1486/monopole')
new=Path('../../round1522/isolate')
def key(r):return int(round(float(r['beta'])*100)),float(r['h']),float(r['e']),int(r['mode'])
def table(path):
 return {key(r):r for r in csv.DictReader(open(path/'summary.csv'))}
orig={key(r):r for r in csv.DictReader(open(root/'summary.csv')) if r['L']=='8' and r['mode']=='0'}
allruns={};flags={};checks=[];rows=[]
for source in [parent,new]:
 meta=table(source)
 for line in (source/'raw.sha256').read_text().splitlines():
  digest,name=line.split()
  f=source/name
  assert hashlib.sha256(f.read_bytes()).hexdigest()==digest
  L,h,dt,e,m,seed,pct=map(float,f.stem.split('_'))
  k=int(pct),h,e,int(m)
  if k in meta:
   allruns[k]=project(np.fromfile(f,dtype='<f8').reshape(9601,37))
   flags[k]=meta[k]['passed']=='True'
baseline=table(parent)
contrasts={}
if (new/'contrasts.csv').exists():
 contrasts={(round(float(r['beta'])*100),float(r['h']),float(r['e'])):r for r in csv.DictReader(open(new/'contrasts.csv'))}
def weighted(z):return (z[:,1]+2*z[:,2])/3
for k,z in sorted(allruns.items()):
 p,h,e,m=k
 kr=p,h,abs(e),3
 kd=p,h,e,0
 if m!=2 or kr not in allruns:continue
 S=project(old[p,0,h])[:,1]
 for method in ['weighted','mean']:
  fn=weighted if method=='weighted' else lambda a:a[:,3]
  if method=='weighted' and abs(e)==.15:
   D=weighted(project(old[p,e,h]));passed=orig[kd]['pass']=='True'
  elif kd in allruns:
   D=fn(allruns[kd]);passed=flags[kd]
  else:continue
  R,N=fn(allruns[kr]),fn(z)
  a=analyze(S,R,D,N)
  if abs(e)==.15:
   checks.append(abs(a['normalized']-float(baseline[k][method])))
   if method=='weighted':checks.append(abs(a['angular']-refs[p/100,e,h]))
  if method=='mean' and k[:3] in contrasts:
   checks.extend(abs(a[c]-float(contrasts[k[:3]][c])) for c in ['normalized','radial','angular','residual'])
  rows.append(dict(beta=p/100,h=h,e=e,method=method,passed=passed and flags[k] and flags[kr] and orig[p,h,0,0]['pass']=='True',readable=all(ages(v)[1] for v in [S,R,D,N]),**a))
assert max(checks,default=0)<1e-8
print(len(rows),'of 32 contrasts',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(*r.values())
