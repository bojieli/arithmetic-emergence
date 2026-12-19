from pathlib import Path
import csv
base=Path('../../round518/breath')
exec((base/'fit.py').read_text().split('def compare')[0])
rows=[]
for family in ['mixed']:
 for speed,folder in [(1,base/'r503_4'),(1.02,Path('1.02')),(.98,Path('0.98')),(1,Path('../../round557/local/1.00'))]:
  try:
   rest,mov=[dict(np.load(folder/(f'{family}_{mode}_'+('2100_1.5_0.05_70.trace.npz' if folder==base/'r503_4' else '0.0_2100_1.5_0.05_70.npz')))) for mode in ('rest','kick')]
  except FileNotFoundError:continue
  group=[]
  for start in [200,400]:
   t=np.arange(start,2051)
   for track,key,z in [('peak','amp','phase'),('centroid','ac','pc')]:
    slope=lambda d,k:np.polyfit(t,d[k][t],1)[0]
    v=slope(mov,track);fast=slope(mov,z)/slope(rest,z)
    (T0,R0,*_),(T,R,*_)=[fit(t,np.log(d[key][t])) for d in (rest,mov)]
    ratio=lambda c:np.sqrt(1-(v/c)**2)
    norm=min(min(d[key])/d[key][0] for d in (rest,mov))
    edge=max(np.max(abs(d['peak']))/((1.08 if folder!=base/'r503_4' else 1.)*2100+70+1050*i) for i,d in enumerate([rest,mov]))
    group.append(dict(folder=str(folder),profile=family,speed=speed,start=start,track=track,v=v,minNorm=norm,maxEdgeFraction=edge,fast=fast,pred1=ratio(1),pred2=ratio(speed),fastChargedPct=100*(fast/ratio(speed)-1),fastRelPct=100*(fast/ratio(1)-1),T0=T0,T=T,r2rest=R0,r2mov=R,cycles=np.ptp(t)/max(T0,T),slow=T0/T,slowRelPct=100*(T0/T/ratio(1)-1)))
  spread=max(np.ptp(x)/np.mean(x) for x in [[row[k] for row in group] for k in ('T0','T')])
  for row in group:row['spread']=spread;row['eligible']=spread<.03 and min(x['cycles'] for x in group)>=2
  rows.extend(group)
  print(family,speed,'v,minnorm,fast,unit,charged,err%,chargedErr%,T0,T,R0,R,slow err%,spread%,eligible',*[round(group[0][k],6) for k in ('v','minNorm','fast','pred1','pred2','fastRelPct','fastChargedPct','T0','T','r2rest','r2mov','slowRelPct')],100*spread,group[0]['eligible'])
with open('scores.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
