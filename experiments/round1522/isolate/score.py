from jobs import schedule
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
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==24
parent=Path('../../round1486/monopole')
def read(f):return np.fromfile(f,dtype='<f8').reshape(9601,37)
def key(name):
 L,h,dt,e,m,seed,pct=map(float,Path(name).stem.split('_'))
 return int(pct),h,e,int(m)
prior={}
for line in (parent/'raw.sha256').read_text().splitlines():
 digest,name=line.split()
 f=parent/name
 assert hashlib.sha256(f.read_bytes()).hexdigest()==digest
 prior[key(name)]=read(f)
data={};hashes=[];physical=[];checks=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name in expected and key(f) not in data
 pct,h,e,m=key(f);a=read(f);data[key(f)]=a
 assert np.isfinite(a).all()
 hashes.append(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+str(f))
 z=project(a);q,ok=ages(z);rates=(q[2400:]-q[:-2400])/1200-1
 rate=max(worst(rates),peak(rates[:,1]-rates[:,2]))
 energy=peak(a[::24,0]/a[0,0]-1)
 charge=peak(a[:,4]/a[0,4]-1)
 retention=a[:,2].min()/a[0,1]
 if m==3:checks.append(peak(z[:,1:3]-z[:,3:4]))
 physical.append(dict(beta=pct/100,h=h,e=e,mode=m,energy=energy,charge=charge,retention=retention,rate=rate,readable=ok,passed=ok and rate<=.0005 and energy<=1e-5 and charge<.001 and retention>=.5,launch=a[0,0]/old[pct,0,h][0,0]))
def mean(a):return ages(project(a)[:,3])[0]
def write(name,rows):
 if not rows:return
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
flags={(round(float(r['beta'])*100),float(r['h']),float(r['e']),int(r['mode'])):str(r['passed'])=='True' for r in [*csv.DictReader(open(parent/'summary.csv')),*physical]}
allruns={**prior,**data};rows=[]
for (p,h,e,m),a in sorted(allruns.items()):
 if m!=2:continue
 rad=data.get((p,h,abs(e),3));un=prior.get((p,h,e,0))
 if rad is None or un is None:continue
 checks.append(peak(a[0,29:]-rad[0,29:]))
 S=ages(project(old[p,0,h])[:,1])[0]
 N=mean(a)-S;D=mean(un)-S;R=mean(rad)-S
 mixed=None
 if abs(e)==.15:
  b=data.get((p,h,e,5))
  if b is None:continue
  checks.extend([peak(b[0,29:]-rad[0,29:]),peak((b[0,13:21]-b[0,29:])-(un[0,13:21]-un[0,29:]))])
  mixed=worst(mean(b)-mean(a))/worst(N)
 keys=[(p,h,e,2),(p,h,e,0),(p,h,abs(e),3)]
 if mixed is not None:keys.append((p,h,e,5))
 if any(k not in flags for k in keys):continue
 rows.append(dict(passed=all(flags[k] for k in keys),beta=p/100,h=h,e=e,normalized=worst(N),radial=worst(R),angular=worst(D),residual=worst(N-R-D)/worst(N),mixed=mixed))
print(len(data),'of 24 batches',len(rows),'of 16 contrasts',len(checks),'checks',max(checks,default=0))
assert max(checks,default=0)<1e-8
if len(rows)==16:assert len(data)==24 and len(checks)==40
write('summary',physical);write('contrasts',rows)
if hashes:Path('raw.sha256').write_text('\n'.join(hashes)+'\n')
for r in rows:print(*r.values())
for r in rows:
 if r['mixed'] is None:continue
 for b in rows:
  if b['beta']==r['beta'] and b['h']==r['h'] and b['e']==r['e']/2:
   print('half lower',r['beta'],r['h'],r['e'],b['residual']<r['residual'])
