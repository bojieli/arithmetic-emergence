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
ctrl={f.stem:f for f in Path('../../round1295/rotation/results').glob('*/*.out')}
cases={f.stem:f for f in Path('../../round1296/combined/results').glob('*/*.out')}
rows=[]
for source,files in [('control',ctrl),('excited',cases)]:
 for tag,f in sorted(files.items()):
  L,h,d,e,m,*seed=tag.split('_')
  ref='_'.join((L,h,d,'0','0'))
  if ref not in ctrl:continue
  rate=read(ctrl[ref])[0][1,2400]/1200
  phase,ok=read(f)
  age=(phase[1,2400:]-phase[1,2400])/rate
  err=age-np.arange(len(age))[:,None]*.5
  err=np.column_stack((err,err[:,0]-err[:,1]))
  row=dict(source=source,tag=tag,shape=float(e)!=0,readable=bool(ok[1].all()))
  for i,name in enumerate(('ordinary','central','pair')):
   row[name+'_age']=float(abs(err[:,i]).max())
   row[name+'_rate']=float(abs(err[2400:,i]-err[:-2400,i]).max()/1200)
   row[name+'_end']=float(err[-1,i]/3600)
  rows.append(row)
print(len(rows),'of 220 calibrated')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for source,shape in sorted(set((r['source'],r['shape']) for r in rows)):
  a=[r for r in rows if (r['source'],r['shape'])==(source,shape)]
  print(source,'deformed',shape,len(a),'readable',sum(r['readable'] for r in a))
  for name in ('ordinary','central','pair'):
   print(name,'max age, worst rate ppm, rate passes, endpoint passes',max(r[name+'_age'] for r in a),max(r[name+'_rate'] for r in a)*1e6,sum(r[name+'_rate']<=.0005 for r in a),sum(abs(r[name+'_end'])<=.0005 for r in a))
