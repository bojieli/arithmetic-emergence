from pathlib import Path
import numpy as np,csv
rows=[]
for p in sorted(Path('noise').glob('*rest*')):
 d=np.load(p);A=d['y']
 B=np.load(p.with_name(p.name.replace('rest','motion')))['y']
 label,_,case,*_=p.stem.split('_')
 print(label,case,end=' ')
 for s,a,b in zip(d['s'],A,B):
  ppm=1e6*(b[:,1]/a[:,1]-np.sqrt(1-b[:,0]**2))
  stable=(np.minimum(a[:,2],b[:,2])>.05)&(np.minimum(a[:,3],b[:,3])>.9)&(np.minimum(a[:,1],b[:,1])>0)
  tracking=np.maximum(a[:,4],b[:,4])<=4
  ok=stable&(abs(ppm)<=500)
  rows.append(dict(family=label,case=case,s=s,passed=int(sum(ok)),usable=int(sum(stable)),tracking=int(sum(tracking)),both=int(sum(ok&tracking)),ppm_med=np.median(ppm),ppm_lo=np.min(ppm),ppm_hi=np.max(ppm),worst_dist=np.maximum(a[:,4],b[:,4]).max()))
  print(f'{sum(ok)}/{sum(tracking)}/{sum(stable)}',end=' ')
 print()
if rows:
 with open('noise.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
