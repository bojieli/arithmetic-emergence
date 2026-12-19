from pathlib import Path
import numpy as np,csv,sys
base=Path('../../round1542/current')
sys.path.insert(0,str(base))
from score import windows
checks=[]
def losses(y,m=75):
 i,o,f=y.T
 t=np.column_stack([i,o,f,i+o,i+f,o-f])
 x=windows(t[:,:3],m)
 i,o,f=x.T
 z=np.column_stack([i,o,f,i+o,i+f,o-f])
 direct=abs(z).sum(axis=0)/m
 double=abs(windows(t[:,:3],2*m)).sum(axis=0)/(2*m)
 u=windows(t[:,3:],2*m)
 direct-=np.r_[double,abs(u).sum(axis=0)/(2*m)]
 a,b=z[:-m],z[m:]
 merged=np.where(a*b<0,np.minimum(abs(a),abs(b)),0).sum(axis=0)/m
 checks.append(float(abs(direct-merged).max()))
 return merged
def key(r):return tuple(float(r[k]) for k in ['beta','h','dt','radius'])
refs={key(r):r for r in csv.DictReader(open(base/'summary.csv'))}
rows=[]
for path in sorted((base/'results/1506').glob('*/*.out')):
 _,h,d,_,pct,_=map(float,path.stem.split('_'))
 k=pct/100,h,d
 if k+(96,) not in refs:continue
 arrays=np.fromfile(path,dtype='<f8').reshape(4,2,7500,3)
 gl=[]
 for radius,(y,z) in zip([12,24,48,96],arrays):
  ref=refs[k+(radius,)]
  a=losses(y);b=losses(z)
  i,o,f,g,c,e=a
  gl.append(g)
  drop=c+e-g
  checks.extend([abs(i+o-g-float(ref['source'])+float(ref['source600'])),abs(drop-float(ref['comp'])+float(ref['comp600'])),abs(2*f-float(ref['prediction']))])
  scale=max(float(ref['comp'])+float(ref['comp600']),1e-14)
  delta=abs(a-b).max()/scale
  corrected=2*f-g
  rows.append(dict(beta=k[0],h=h,dt=d,radius=radius,inside=i,outside=o,transfer=f,total=g,core=c,exterior=e,drop=drop,corrected=corrected,residual=drop-corrected,improved=abs(drop-corrected)<abs(drop-2*f),relative=abs(drop-corrected)/max(abs(drop),1e-14),quad=delta,flag=ref['flag']=='True' or delta>.01))
 checks.append(float(np.ptp(gl)))
assert max(checks,default=0)<1e-8
print(len(rows)//4,'of 24 batches',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(*r.values())
