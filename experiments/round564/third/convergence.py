"""Compare identical detector and time-window choices across R546/555/564."""
from pathlib import Path
import csv
exec(Path('../../round518/breath/fit.py').read_text().split('def compare')[0])
folders={1.5:Path('../../round546/transfer'),1.25:Path('../../round555/refine'),1.:Path('.')}
q4=(1.25**4-1)/(1.5**4-1.25**4)
def save(path,rows):
 with open(path,'w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def strong(h):
 return {(r['family'],int(r['start']),r['track']):r for r in csv.DictReader(open(folders[h]/'scores.csv')) if r['mode']=='strong'}
def load_pair(family,h,mode):
 folder=folders[h]
 if mode=='rest' and h==1.5:folder=Path('../../round536/size')
 T=2500 if mode=='strong' else 2100
 out=[]
 for s in ['','-']:
  path=folder/f'{family}_{mode}_{s}0.005_{T}_{h}_0.05_70.npz'
  a=dict(np.load(path))
  assert all(len(v)==T+1 and np.isfinite(v).all() for v in a.values())
  assert min(np.min(a[k]) for k in ['amp','ac'])>0
  out.append(a)
 return out
def slope(a,key,t):
 return np.array([np.polyfit(t,d[key][t],1)[0] for d in a])
def rows(h):
 data=strong(h)
 assert len(data)==8
 for fam in ('pure','mixed'):
  a=load_pair(fam,h,'strong')
  b=load_pair(fam,h,'rest')
  for start in [200,400]:
   t=np.arange(start,2051)
   for track,amp,ph in [('peak','amp','phase'),('centroid','ac','pc')]:
    d=data[(fam,start,track)]
    v=slope(a,track,t)
    pred=np.sqrt(1-v**2)
    fast=slope(a,ph,t)/slope(b,ph,t)
    assert np.isclose(1e6*np.mean(fast-pred),float(d['fastPPM']),atol=1e-6)
    T,R,*_=fit(t,np.log(a[0][amp][t]/a[1][amp][t]))
    T0=float(d['p0'])
    yield dict(family=fam,start=start,track=track,h=h,v=v.mean(),fastPPM=float(d['fastPPM']),slowErrPct=float(d['slowErrPct']),slowCommonPct=100*(T0/T/pred.mean()-1),commonCycles=np.ptp(t)/max(T,T0),commonR2=R,fastPlusPPM=1e6*(fast-pred)[0],fastMinusPPM=1e6*(fast-pred)[1])
def compare(records):
 for family in ('mixed','pure'):
  for start in (200,400):
   for track in ('peak','centroid'):
    r=[d for d in records if (d['family'],d['start'],d['track'])==(family,start,track)]
    assert [d['h'] for d in r]==list(folders)
    for key in ('fastPPM','slowErrPct','slowCommonPct','v','fastPlusPPM','fastMinusPPM'):
     a,b,c=[d[key] for d in r]
     delta_coarse=b-a
     delta_fine=c-b
     ratio=delta_fine/delta_coarse if delta_coarse else np.nan
     rich1=b+(b-a)/((1.5/1.25)**4-1)
     rich2=c+(c-b)/(1.25**4-1)
     yield dict(family=family,start=start,track=track,key=key,h15=a,h125=b,h10=c,ratio=ratio,coarseRichardson=rich1,fineRichardson=rich2,interceptShift=rich2-rich1,predictionResidual=delta_fine-q4*delta_coarse)
if __name__=='__main__':
 records=[r for h in folders for r in rows(h)]
 save('matched.csv',records)
 comp=list(compare(records))
 save('convergence.csv',comp)
 print('rho fourth-order',q4)
 for d in comp:
  if d['key'] in ('fastPPM','slowErrPct','slowCommonPct'):
   print(d['family'],d['start'],d['track'],d['key'],*[round(d[k],6) for k in ('h15','h125','h10','ratio','coarseRichardson','fineRichardson','predictionResidual')])
 for fam in ('mixed','pure'):
  sub=[d for d in records if d['family']==fam]
  print(fam,'minimum common cycles',min(d['commonCycles'] for d in sub),'min R2',min(d['commonR2'] for d in sub))
