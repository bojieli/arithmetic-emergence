import numpy as np,csv
from pathlib import Path
def read(f):
 a=np.fromfile(f,dtype='<f8').reshape(9601,12)
 assert np.isfinite(a).all()
 z=a[:,0:4:2]+1j*a[:,1:4:2]
 v=a[:,8::2]+1j*a[:,9::2]
 q=np.stack((z,(z-1j*v/[.4156269377774534,.3594356706798569])/2))
 phase=np.unwrap(np.angle(q),axis=1)
 ok=np.all((abs(q[:,1:]/q[:,:1])>.05)&(np.diff(phase,axis=1)>0)&(np.diff(phase,axis=1)<np.pi),axis=2)
 return phase-phase[:,:1],ok
def pair(base,case):
 a,ok=read(base);b,ok2=read(case)
 return b-a,a[:,-1]/4800,ok&ok2
ctrl={f.stem:f for f in Path('../../round1295/rotation/results').glob('*/*.out')}
cases={f.stem:f for f in Path('../../round1296/combined/results').glob('*/*.out')}
rows=[]
for tag,f in sorted(cases.items()):
 base,seed=tag.rsplit('_',1)
 if base not in ctrl:continue
 L,h,d,e,m=base.split('_')
 delta,rate,ok=pair(ctrl[base],f)
 err=abs(np.diff(delta/rate[:,None],axis=2))[:,:,0]
 mixed=None
 s='4_1_0.0625_0_0'
 if L=='4' and float(e) and s in ctrl and s+'_'+seed in cases:
  ref,r,_=pair(ctrl[s],cases[s+'_'+seed])
  mixed=abs(np.diff((delta-ref)/r[:,None],axis=2))[:,:,0]
 for i,name in enumerate(['raw','forward']):
  for stop in [1200,2400,3600,4800]:
   n=2*stop
   rows.append(dict(base=base,seed=seed,shape=float(e)!=0,kind=name,stop=stop,readable=bool(ok[i,:n].all()),error=float(err[i,:n+1].max()),mixed=float(mixed[i,:n+1].max()) if mixed is not None else None))
print(len(rows)//8,'of 120 matched')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for kind in ['raw','forward']:
  for stop in [1200,2400,3600,4800]:
   a=[x for x in rows if x['shape'] and x['kind']==kind and x['stop']==stop]
   if not a:continue
   b=[x['mixed'] for x in a if x['mixed'] is not None]
   print(kind,stop,len(a),'readable,age',sum(x['readable'] for x in a),sum(x['error']<.05 for x in a),'range',min(x['error'] for x in a),max(x['error'] for x in a),'mixed count,max',len(b),max(b,default=None))
