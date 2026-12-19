import sys
from pathlib import Path
base=Path('../../round1480/profile')
sys.path.insert(0,str(base))
from score import evaluate,decode,measure,locations
import csv,json,statistics,numpy as np
def infer(local,B,w):
 if local is None or w is None or B is None or B<=0:return None
 logamp=np.log(local)+1.5*np.log(w)+.125*.95/B*(w**-2-1) if local>0 else -np.inf
 return float(np.exp(logamp)) if -350<logamp<350 else None
def compare(f,signals,original,metadata,code):
 a=decode(signals,3)
 old=evaluate(signals,original,code)
 ratios=json.loads(f.read_text())
 prev=json.loads(signals.with_suffix('.json').read_text())
 rows=[]
 for i,(x,r,v) in enumerate(zip(old,ratios,prev,strict=True)):
  assert all(r[k]==v[k] for k in v)
  amp=infer(x['local'],original[14+2*i]['B'],r['ratio'])
  m=[measure(a[loc][i],loc,x['h'],amp,2) if amp!=None else None for loc in locations]
  gap=max(g['Gap'] for g in m) if all(m) else None
  rate=max(max(g['Individual'],g['Pair']) for g in m) if all(m) else None
  passed=x['other'] and gap!=None and gap<=.05 and rate<=.0005
  ref=metadata[x['seed'],code,x['eps']]
  for k in ['local','localGap','localRate','integrated','integratedGap','integratedRate']:
   assert (x[k] is None and not ref[k]) or abs(float(ref[k])-x[k])<1e-10
  actual=[.8,1,1.25][code]
  rows.append(dict(x,width=r['ratio'],relative=abs(r['ratio']/actual-1) if r['ratio'] else None,amplitude=amp,ampError=abs(amp/x['integrated']-1) if amp and x['integrated'] else None,blindGap=gap,blindRate=rate,blindPass=passed,change=abs(gap-x['integratedGap']) if gap!=None and x['integratedGap']!=None else None))
 return rows
def main():
 rows=[];metadata={}
 if (base/'summary.csv').exists():
  for r in csv.DictReader(open(base/'summary.csv')):metadata[int(r['seed']),int(r['code']),float(r['eps'])]=r
 for f in sorted(Path('results').glob('*/*.out')):
  signals=base/'results/1479'/f.parent.name/f.name
  code,seed=map(int,f.stem.split('_')[-2:])
  if (seed,code,.01) not in metadata:continue
  old=json.loads((Path('../../round1479/aperture/results')/f.parent.name/f.name).read_text())
  rows.extend(compare(f,signals,old['rows'],metadata,code))
 assert len({(r['seed'],r['code'],r['eps']) for r in rows})==len(rows)
 print(len(rows)//3,'of 24 batches')
 if not rows:return
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for e in [.003,.006,.01]:
  for code in range(3):
   g=[r for r in rows if r['eps']==e and r['code']==code]
   if g:print(e,code,len(g),sum(r['relative']!=None and r['relative']<.02 for r in g),*[sum(r[k] for r in g) for k in ['localPass','integratedPass','blindPass']],*[statistics.median(v) if (v:=[r[k] for r in g if r[k]!=None]) else None for k in ['relative','ampError','blindGap','change']])
if __name__=='__main__':main()
