from pathlib import Path
import numpy as np,csv
def slope(x):
 t=np.arange(len(x));t=t-t.mean()
 return t@x/(t@t)
def clocks(A,B):
 out={}
 for j,prefix in enumerate(['','cent_']):
  a=A['data'][j];b=B['data'][j]
  vals={}
  for l,r,key in [(200,900,''),(200,500,'early_'),(600,900,'late_')]:
   v=slope(b[0,l:r+1]);f=slope(a[2,l:r+1]);g=slope(b[2,l:r+1])
   vals[key+'v']=v;vals[key+'rest']=f;vals[key+'moving']=g
   vals[key+'ppm']=1.e6*(g/f-np.sqrt(1-v*v)) if abs(v)<1 else np.nan
  w=20
  slope_track=np.correlate(b[0],np.arange(-w,w+1),mode='valid')/np.sum(np.arange(-w,w+1)**2)
  slope_track=np.pad(slope_track,w,mode='edge')
  if np.max(abs(slope_track))<1:
   d=np.sqrt(1-slope_track**2);age=np.r_[0,np.cumsum((d[1:]+d[:-1])/2)]
   pred=np.interp(age,np.arange(len(d)),a[2])
   vals['age_ppm']=1e6*((b[2,-1]-b[2,200])-(pred[-1]-pred[200]))/(a[2,-1]-a[2,200])
  else:vals['age_ppm']=np.nan
  vals['min_amp']=min(min(t[1,200:])/t[1,0] for t in (a,b))
  vals['min_overlap']=min(min(t[3,200:]) for t in (a,b))
  vals['usable']=int(vals['min_amp']>.05 and vals['min_overlap']>.9 and min(vals['rest'],vals['moving'])>0 and np.isfinite(vals['ppm']))
  vals['time_pass']=int(vals['usable'] and abs(vals['ppm'])<=500)
  vals['time100']=int(vals['usable'] and abs(vals['ppm'])<=100)
  out.update({prefix+k:v for k,v in vals.items()})
 return out
def energy(A,B):
 out={}
 for x,k in [(A,'rest'),(B,'motion')]:
  e=x['en'];ratio=e/e[:,0,None]
  for i,r in enumerate([24,36,60]):
   out[k+str(r)+'_initial']=e[i,0]
   out[k+str(r)+'_min']=ratio[i,20:].min()
   out[k+str(r)+'_tail']=np.median(ratio[i,70:])
  out[k+'_excess']=np.max(abs(x['energy'])+60+np.arange(0,901,10)-x['edge'])
  out[k+'_offset']=np.max(abs(x['energy']-x['data'][0,0,::10]))
  out[k+'_energy_v']=slope(x['energy'][20:])/10
 out['loc_min']=min(out['rest36_min'],out['motion36_min'])
 out['loc_pass']=int(out['loc_min']>=.8)
 return out
rows=[]
for p in sorted(Path('compact').glob('*_rest*.npz')):
 family,_,case,T,h,dt=p.stem.split('_')
 q=p.with_name(p.name.replace('rest','motion'))
 if not q.exists():continue
 a,b=map(np.load,(p,q))
 row=dict(family=family,case=case,h=float(h),dt=float(dt),**energy(a,b),**clocks(a,b))
 rows.append(row)
 print(family,case,h,dt,*(f'{x}={row[x]:.6g}' for x in 'loc_min motion36_tail motion_offset motion_excess v ppm early_ppm late_ppm cent_ppm age_ppm min_amp min_overlap loc_pass usable time_pass'.split()))
 if case=='B':
  orig=np.load(p.with_name(p.name.replace('_B_','_A_')))
  print('  rest identity',*[np.max(abs(a[k]-orig[k])) for k in ('data','en','energy')])
if rows:
 with open('pairs.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
