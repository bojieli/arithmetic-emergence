from pathlib import Path
import csv
exec(Path('../../round518/breath/fit.py').read_text().split('def compare')[0])
def forecasts(f):
 rows=[l.split() for l in Path(f).read_text().splitlines()]
 return {tuple(r[:4]):np.array(r[-3:],float) for r in rows}
a,b=map(forecasts,['predictions.txt','quadratic.txt'])
rows=[]
for fam in ['mixed','pure']:
 for start in ['200','400']:
  t=np.arange(int(start),2051)
  for det,key,ph in [('peak','amp','phase'),('centroid','ac','pc')]:
   for mode in ['rest','kick']:
    ix=fam,start,det,mode
    try:pair=[dict(np.load(f'{fam}_{mode}_{s}0.0025_2100_1.5_0.05_70.npz')) for s in ('','-')]
    except FileNotFoundError:continue
    u,w=[np.log(d[key][t]) for d in pair]
    slopes=lambda k:np.array([np.polyfit(t,d[k][t],1)[0] for d in pair])
    v=slopes(det);c=slopes(ph)
    periods=[fit(t,x) for x in [u,w,u-w]]
    p=np.array(periods)[:,0]
    print(*ix,'P,errors % primary,quadratic',*map(lambda x:np.round(x,4),[p,100*(p/a[ix]-1),100*(p/b[ix]-1)]))
    for i,label in enumerate(['plus','minus','diff']):
     rows.append(dict(family=fam,start=start,det=det,mode=mode,label=label,P=p[i],R2=periods[i][1],cycles=np.ptp(t)/p[i],linearPct=100*(p[i]/a[ix][i]-1),quadPct=100*(p[i]/b[ix][i]-1),v=np.r_[v,v.mean()][i],c=np.r_[c,c.mean()][i]))
    if mode=='rest':rest=p,c
    elif any(r['mode']=='rest' and (r['family'],r['start'],r['det'])==ix[:3] for r in rows):
     pred=np.sqrt(1-v*v)
     print('slow relative %, fast ppm',np.round(100*(rest[0]/p/np.r_[pred,pred.mean()]-1),4),np.round(1e6*(c/rest[1]-pred),2))
if rows:
 with open('scores.csv','w') as f:
  writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
for fam in ['mixed','pure']:
 for label in ['plus','minus','diff']:
  group=[r for r in rows if r['family']==fam and r['label']==label]
  if len(group)!=8:continue
  spread=max(np.ptp(x)/np.mean(x) for x in [[r['P'] for r in group if r['mode']==m] for m in ['rest','kick']])
  cycles=min(r['cycles'] for r in group)
  print(fam,label,'min cycles, spread %, eligible, worst absolute forecast errors %',cycles,100*spread,cycles>=2 and spread<.03,*[max(abs(r[k]) for r in group) for k in ['linearPct','quadPct']])
