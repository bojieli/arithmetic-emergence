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
test='--fixture' in sys.argv
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==24
files=sorted(Path('results').glob('*/*.out'))
rows={};checks=[];hashes=[]
for f in ([Path(k) for k in expected] if test else files):
 L,h,dt,e,mode,seed,pct=expected[f.name]
 base=old[pct,0,h]
 if test:
  source=old[pct,np.sign(e)*.15,h]
  a=np.column_stack([source,(source[:,13:21]+2*source[:,21:29])/3])
 else:
  a=np.fromfile(f,dtype='<f8').reshape(9601,37)
  hashes.append(hashlib.sha256(a).hexdigest()+'  '+str(f))
 assert np.isfinite(a).all()
 z=project(a)
 q,ok=ages(z)
 weighted,valid=ages((z[:,1]+2*z[:,2])/3)
 ref,good=ages(project(base)[:,1])
 assert good
 rates=(q[2400:]-q[:-2400])/1200-1
 local=max(worst(rates[:,:3]),peak(rates[:,1]-rates[:,2]))
 meanrate=worst(rates[:,3])
 wrate=worst((weighted[2400:]-weighted[:-2400])/1200-1)
 energy=peak(a[::24,0]/a[0,0]-1)
 charge=peak(a[:,4]/a[0,4]-1)
 retention=a[:,2].min()/a[0,1]
 physical=bool(energy<=1e-5 and charge<.001 and retention>=.5)
 key=pct,h,e,mode
 assert key not in rows
 row=dict(beta=pct/100,h=h,e=e,mode=mode,launch=a[0,0]/base[0,0],energy=energy,charge=charge,retention=retention,physical=physical,readable=ok,localrate=local,meanrate=meanrate,passed=physical and ok and max(local,meanrate)<=.0005,weightedrate=wrate,weightedvalid=valid,agegap=peak(q[:,1]-q[:,2]),mean=worst(q[:,3]-ref),weighted=worst(weighted-ref),alias=worst(weighted-q[:,3]))
 if mode==0 and abs(e)==.15:
  checks.extend([peak(a[:,:29]-old[pct,e,h]),abs(row['weighted']-refs[pct/100,e,h])])
 if test:assert row['alias']<1e-8
 rows[key]=row
print(len(rows),'of 24 batches',len(checks),'checks',max(checks,default=0))
assert max(checks,default=0)<1e-7
if len(rows)==24:assert len(checks)==16
if test or not rows:sys.exit()
Path('raw.sha256').write_text('\n'.join(hashes)+'\n')
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,next(iter(rows.values())));w.writeheader();w.writerows(rows.values())
for (pct,h,e,m),r in sorted(rows.items()):
 print(pct,h,e,m,r['passed'],r['mean'],r['weighted'],r['alias'],r['launch'])
 if abs(e)==.15 and not m and (pct,h,e/2,0) in rows and (pct,h,e,2) in rows:
  print('half/full and normalized/full',rows[pct,h,e/2,0]['mean']/r['mean'],rows[pct,h,e,2]['mean']/r['mean'])
