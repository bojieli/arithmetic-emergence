from pathlib import Path
import numpy as np,json,itertools,hashlib,csv
root=Path('../../round1377/shape')
def refs(path):
 return {(float(r['beta']),float(r['e']),int(r['mode']),int(r['L']),float(r['h'])):r for r in csv.DictReader((path/'summary.csv').open())}
old=refs(root)
previous=refs(Path('../../round1484/angular'))
peak=lambda a:float(abs(a).max())
def certify(y,x):
 assert np.all(np.diff(x)>0)
 slope=y[-1]/x[-1]
 r=y-slope*x
 lo,hi=-2.,2.
 neg=pos=None
 for _ in range(56):
  b=(lo+hi)/2
  err=r-b*x
  imax,j=int(err.argmax()),int(err.argmin())
  if imax>j:lo=b;pos=(imax,j)
  else:hi=b;neg=(imax,j)
 assert neg and pos
 def bound(ijk):
  i,j,k=ijk
  return abs(y[j]-y[i]-(y[k]-y[i])*(x[j]-x[i])/(x[k]-x[i]))/2
 cert=max(itertools.combinations(sorted(set(pos+neg+(0,len(x)-1))),3),key=bound)
 lower=bound(cert)
 off=(err.max()+err.min())/2
 upper=peak(y-(slope+b)*x-off)
 assert -1e-9<=upper-lower<1e-8
 return dict(lower=lower,upper=upper,slope=slope+b,offset=off,witness=[[1200+j/2,x[j],y[j]] for j in cert])
def age(z):
 step=np.angle(z[1:]*z[:-1].conj())
 ok=bool(step.min()>0 and step.max()<np.pi and (abs(z)/abs(z[:1])).min()>.05)
 p=np.unwrap(np.angle(z),axis=0)
 f=(p[2400]-p[0])/1200
 return (p[2400:]-p[2400])/f,f,ok
def stats(a,ref):
 d=a-ref
 rates=(a[2400:]-a[:-2400])/1200-1
 return dict(individual=peak(d),pair=peak(d[:,0]-d[:,1]),rate=peak(rates),ratepair=peak(rates[:,0]-rates[:,1]))
data={};checks=[];out=[];bounds=[]
for line in (root/'raw.sha256').read_text().splitlines():
 digest,name=line.split()
 f=root/name
 assert hashlib.sha256(f.read_bytes()).hexdigest()==digest
 L,h,dt,e,m,seed,pct=map(float,f.stem.split('_'))
 key=pct/100,e,m,L,h
 b=np.fromfile(f,dtype='<f8').reshape(9601,29)[:,13:].reshape(-1,2,8)
 z=b[:,:,0:4:2]+1j*b[:,:,1:4:2]-1j*(b[:,:,4:8:2]+1j*b[:,:,5:8:2])/np.array([.4156269377774534,.3594356706798569])
 a,v,ok=age(z)
 assert ok
 checks.extend([abs(peak(a[:,0]-a[:,1])-float(old[key]['agegap'])),abs(peak((a[:,0]*v[0]-a[:,1]*v[1])*3/(v[0]+2*v[1]))-float(previous[key]['shared']))])
 data[key]=a,z
assert len(data)==24 and max(checks)<1e-8
for (beta,e,m,L,h),(a,z) in sorted(data.items()):
 if not e:continue
 row=dict(beta=beta,e=e,mode=int(m),L=int(L),h=h)
 cert=[certify(a[:,0,j],a[:,1,j]) for j in range(2)]
 bounds.append(dict(row,certificates=cert))
 row.update(lower0=cert[0]['lower'],lower1=cert[1]['lower'])
 ref=data[beta,0,0,L,h][0][:,0]
 u,_,ok=age((z[:,0]+2*z[:,1])/3)
 row['readable']=ok
 for name,y in [('ages',(a[:,0]+2*a[:,1])/3),('signal',u)]:
  s=stats(y,ref)
  row.update({name+'_'+k:v for k,v in s.items()})
  row[name]=max(s['individual'],s['pair'])
 out.append(row)
print(len(out),'deformations',len(checks),'checks',max(checks))
Path('bounds.json').write_text(json.dumps(bounds,allow_nan=False,indent=2))
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,out[0]);w.writeheader();w.writerows(out)
for r in out:print(*[round(r[k],7) for k in ['beta','e','mode','L','h','lower0','lower1','ages','signal']])
