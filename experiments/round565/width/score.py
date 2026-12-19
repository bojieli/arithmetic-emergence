from pathlib import Path
import csv
exec(Path('../../round518/breath/fit.py').read_text().split('def compare')[0])
def load(fam,mode):
 folder=Path('../../round536/size') if fam=='1.00' else Path(fam)
 T=2100
 return [dict(np.load(folder/f'mixed_{mode}_{s}0.005_{T}_1.5_0.05_70.npz')) for s in ('','-')]
out=[]
for family,mode in [(f,'kick') for f in ['1.00','1.02','0.98']]:
 try:r,m=load(family,'rest'),load(family,mode)
 except FileNotFoundError:continue
 rows=[]
 for start in [200,400]:
  t=np.arange(start,2051);q=np.arange(start,2051)
  for x,y,z in [('peak','amp','phase'),('centroid','ac','pc')]:
   slope=lambda pair,k,t:np.array([np.polyfit(t,d[k][t],1)[0] for d in pair])
   v=slope(m,x,t);vq=slope(m,x,q)
   pred=np.sqrt(1-v*v).mean();fast=slope(m,z,q)/slope(r,z,q)
   period=lambda pair,t:fit(t,np.log(pair[0][y][t]/pair[1][y][t]))[:2]
   T0,R0=period(r,q);T,R=period(m,t)
   alt=np.mean(np.sqrt(1-(v/float(family))**2))
   row=dict(fastUnitPct=100*(fast.mean()/pred-1),fastAltPct=100*(fast.mean()/alt-1),slowAltPct=100*(T0/T/alt-1),family=family,mode=mode,start=start,track=x,v=v.mean(),vcommon=vq.mean(),p0=T0,p=T,R20=R0,R2=R,cycles=min(np.ptp(t)/T,np.ptp(q)/T0),slow=T0/T,fast=fast.mean(),pred=pred,slowErrPct=100*(T0/T/pred-1),fastPPM=1e6*(fast-np.sqrt(1-vq*vq)).mean())
   if mode=='strong' and family=='pure':
    zero=Path('../../round542/gradient/pure_strong_0.0_2500_1.5_0.05_70.npz')
    if zero.exists():
     estimate=np.mean([np.log(d[y][t]) for d in m],0)
     actual=np.log(np.load(zero)[y][t])
     print('zero period forecast,actual',fit(t,estimate)[0],fit(t,actual)[0])
   rows.append(row)
 spread=max(np.ptp(a)/np.mean(a) for a in [[r[k] for r in rows] for k in ['p0','p']])
 for row in rows:
  row['spread']=spread;row['eligible']=spread<.03 and min(s['cycles'] for s in rows)>=2
  print(family,mode,row['start'],row['track'],*[round(row[k],6) for k in ['v','slowErrPct','fastPPM','fastUnitPct','fastAltPct','slowAltPct','cycles','spread']],row['eligible'])
 out.extend(rows)
if out:
 with open('scores.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
