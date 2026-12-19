from pathlib import Path
import numpy as np,csv
rows=[]
for p in sorted(Path('volume').glob('*_motion_*')):
 family,mode,case,T,h,dt=p.stem.split('_')
 q=p.with_name(p.name.replace('motion','rest'))
 if not q.exists():continue
 d=np.load(p);a=np.load(q)['y'];b=d['y'];gam=float(d['gamma'])
 t=np.arange(0,901,10)
 x=np.load('compact/'+p.name)['data'][0,0]
 u=np.arange(-20,21);v=np.pad(np.correlate(x,u)/(u@u),20,mode='edge')
 w=np.sqrt(1-v*v);tau=np.r_[0,np.cumsum((w[:-1]+w[1:])/2)][::10]
 assert len(tau)==len(t)
 row=dict(family=family,case=case,h=h,dt=dt,gamma=gam)
 for i,R in enumerate([24,36,60]):
  rest=a[:,0,i,0]/a[0,0,i,0]
  ref=np.interp(tau,t,rest)
  for j,shape in enumerate(['round','ellipsoid']):
   obs=b[:,j,i,0]/b[0,j,i,0]
   for name,y in [('lab',rest),('age',ref)]:
    err=np.log(obs/y)
    for start,end in [(200,900),(200,500),(600,900)]:
     measure=err[(t>=start)&(t<=end)]
     row[f'{shape}_{R}_{name}_{start}_{end}']=np.mean(measure**2)**.5
 for j,shape in enumerate(['round','ellipsoid']):
  ratio=b[:,j,2,2]/b[:,j,2,3]
  row[f'{shape}_ratio']=np.median(ratio[70:])
  row[f'{shape}_ratio_offset']=np.median(ratio[70:])*gam-1
 row['rest_ratio']=np.median(a[70:,0,2,2]/a[70:,0,2,3])
 for name,y in [('rest',a),('motion',b)]:
  E=y[:,0,:,0]
  row[name+'_loss36']=1-E[-1,1]/E[0,1]
  row[name+'_loss60_in36']=(E[0,2]-E[-1,2])/E[0,1]
  for i in (0,1):row[name+f'_shell{i}']=((E[-1,i+1]-E[-1,i])-(E[0,i+1]-E[0,i]))/E[0,1]
  assert abs(row[name+'_loss36']-row[name+'_loss60_in36']-row[name+'_shell1'])<1e-12
 rows.append(row)
 print(family,case,h,dt,*[round(row[k],6) for k in ['round_36_lab_200_900','round_36_age_200_900','ellipsoid_36_lab_200_900','ellipsoid_36_age_200_900','rest_ratio','round_ratio','ellipsoid_ratio','motion_loss36','motion_shell1','motion_loss60_in36']])
if rows:
 with open('volume.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
