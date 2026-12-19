from pathlib import Path
import numpy as np,csv
def slope(x):
 t=np.arange(len(x));t=t-t.mean()
 return t@x/(t@t)
rows=[]
for r in csv.DictReader(open('pairs.csv')):
 family,case,h,dt=[r[k] for k in ('family','case','h','dt')]
 def load(k,d):return np.load(f'{d}/{family}_{k}_{case}_900_{h}_{dt}.npz')
 try:a,b=[load(k,'stable') for k in ('rest','motion')]
 except FileNotFoundError:continue
 base=[load(k,'compact')['data'][0,:,:881] for k in ('rest','motion')]
 row={k:r[k] for k in ('family','case','h','dt','loc_pass')}
 for label,pair in [('original',base),('track',[a['track'],b['track']]),('fast',[a['fast'],b['fast']])]:
  x,z=pair;v=slope(z[0,200:])
  amp=min(min(y[1,200:])/y[1,0] for y in pair)
  coh=min(min(y[3,200:]) for y in pair)
  err=(slope(z[2,200:])/slope(x[2,200:])-np.sqrt(1-v*v))*1e6
  row.update({label+'_'+k:v for k,v in dict(v=v,amp=amp,coh=coh,ppm=err,passed=int(amp>.05 and coh>.9 and abs(err)<=500 and slope(z[2,200:])>0 and slope(x[2,200:])>0)).items()})
 row['worst_dist']=float(max(abs(b['track'][0,200:]-base[1][0,200:])))
 for k in ['s5','s20','s1','steering']:row[k]=min(float(d[k]) for d in [a,b])
 print(family,case,h,dt,*[round(row[k],3) for k in ('original_ppm','track_ppm','fast_ppm','worst_dist','track_amp','s5','s20')],row['track_passed'],row['fast_passed'])
 rows.append(row)
if rows:
 with open('stable.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
