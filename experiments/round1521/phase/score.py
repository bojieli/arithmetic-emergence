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
def split(z,base):
 def parts(v):
  p=np.unwrap(np.angle(v),axis=0)
  return p[2400:]-p[2400],(p[2400]-p[0])/1200
 P,r=parts(z);Q,s=parts(base)
 d=trio(P/r-Q/s)
 late=trio((P-Q)/s);cal=trio(P*(1/r-1/s))
 rev=trio((P-Q)/r);early=trio(Q*(1/r-1/s))
 assert max(peak(d-late-cal),peak(d-rev-early))<1e-8
 i,j=np.unravel_index(abs(d).argmax(),d.shape)
 return dict(time=1200+i*.5,component=j,signed=d[i,j],later=late[i,j],calibration=cal[i,j],reverseLater=rev[i,j],reverseCal=early[i,j],common=peak(late),commonRatio=peak(late)/peak(d))
source=Path('../../round1486/monopole')
def key(r):return float(r['beta']),float(r['h']),float(r['e']),int(r['mode'])
table={key(r):r for r in csv.DictReader(open(source/'summary.csv'))}
rows={};checks=[]
for line in (source/'raw.sha256').read_text().splitlines():
 digest,name=line.split()
 f=source/name
 assert hashlib.sha256(f.read_bytes()).hexdigest()==digest
 L,h,dt,e,m,seed,pct=map(float,f.stem.split('_'))
 k=pct/100,h,e,int(m)
 if k not in table:continue
 r=table[k]
 z=project(np.fromfile(f,dtype='<f8').reshape(9601,37))
 control=project(old[pct,0,h])[:,1]
 a=split(z[:,3],control)
 b=split((z[:,1]+2*z[:,2])/3,control)
 checks.extend([abs(abs(t['signed'])-float(r[c])) for t,c in [(a,'mean'),(b,'weighted')]])
 original=refs[pct/100,np.sign(e)*.15,h]
 rows[k]=dict(beta=pct/100,h=h,e=e,mode=int(m),passed=r['passed'],**a,weightedRatio=abs(b['signed'])/original)
assert max(checks,default=0)<1e-8
print(len(rows),'of 24 batches',len(checks),'checks',max(checks,default=0))
for k,x in sorted(rows.items()):
 ref=rows.get((k[0],k[1],np.sign(k[2])*.15,0))
 x['directRatio']=abs(x['signed']/ref['signed']) if ref else None
 print(*k,*[round(x[c],7) for c in ['time','component','signed','later','calibration','commonRatio','weightedRatio']],x['directRatio'])
if rows:
 with open('summary.csv','w') as f:
  writer=csv.DictWriter(f,next(iter(rows.values())));writer.writeheader();writer.writerows(rows.values())
