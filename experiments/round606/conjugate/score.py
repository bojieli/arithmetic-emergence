import numpy as np,csv
from pathlib import Path
def load(fam,tag,mode):
    root=Path('../../round518/breath')/('r503_5' if fam=='weak' else 'r503_4')
    name=(root/f'{fam}_{mode}_2100_1.5_0.05_70.trace.npz' if tag=='native' else Path(f'{fam}_{mode}_{float(tag)}_1000_1.5_0.05_70.npz'))
    with np.load(name) as a:return dict(a)
def sample(a,track,t):
    k,z=('amp','phase') if track=='peak' else ('ac','pc')
    slope=lambda key:np.polyfit(t,a[key][t],1)[0]
    w=slope(z)
    return dict(v=slope(track),freq=abs(w),phaseStd=np.std(a[z][t]-w*t),logAmpStd=np.std(np.log(a[k][t])),minAmp=min(a[k][:951])/a[k][0])
rows=[]
for fam in ['mixed','pure','weak']:
 for tag in ['native','0']:
  try:r,m=[load(fam,tag,mode) for mode in ['rest','kick']]
  except FileNotFoundError:continue
  for start in (200,400):
   for track in ('peak','centroid'):
    t=np.arange(start,951)
    first=sample(r,track,t);second=sample(m,track,t)
    ref=sample(load(fam,'native','rest'),track,t)
    shift=1e6*(first['freq']/ref['freq']-1)
    v=second['v']
    dil=100*(second['freq']/first['freq']/np.sqrt(1-v*v)-1) if abs(v)<1 else np.nan
    row=dict(family=fam,tag=tag,start=start,track=track,restShiftPPM=shift,dilationPct=dil,valid=min(first['minAmp'],second['minAmp'])>.5 and abs(dil)<.2)
    row.update({'rest_'+k:v for k,v in first.items()});row.update(second);rows.append(row)
    if start==200 and track=='peak':print(fam,tag,*[round(row[k],6) for k in ('restShiftPPM','rest_logAmpStd','v','dilationPct','minAmp','phaseStd')],row['valid'])
with open('scores.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for row in rows:
 if row['tag']=='native':continue
 ref=next(a for a in rows if a['tag']=='native' and all(a[k]==row[k] for k in ('family','start','track')))
 e=1e4*(row['dilationPct']-ref['dilationPct'])
 print(row['family'],row['start'],row['track'],row['restShiftPPM'],e)
 assert max(abs(e),abs(row['restShiftPPM']))<.01
