from pathlib import Path
import csv,json,numpy as np,statistics,gzip,base64
source=Path('../../round1434/spatial')
gains=json.loads((source/'gains.json').read_text())
locations=['site','observer']
def decode(f,n):
 v=np.fromfile(f,dtype='<f8').reshape(n,-1,2)
 j=28201 if n==2 else 56401
 assert v.shape[1]==2*j-(8 if n==2 else 16)
 return {loc:y*np.array(gains[loc][:2]) for loc,y in zip(locations,[v[:,:j],v[:,j:]])}
training=[]
for run,ref in [(1392,1424),(1343,1432)]:
 f,=Path(f'../../round1476/detector/results/{run}').glob('*/*.out')
 a=decode(f,2)
 file,=Path(f'../../round{ref}').glob('*/tables.json')
 for loc in locations:
  n,buf=json.loads(file.read_text())[loc]
  original=np.frombuffer(gzip.decompress(base64.b64decode(buf)),dtype='<f8').reshape(-1,2)[:n:2]
  assert abs(original-a[loc][1]).max()<1e-9
 training.append(a)
def measure(y,loc,h,e,p):
 if not np.isfinite(y).all():return None
 w=(e**p-.003**p)/(.006**p-.003**p) if p else 1
 c,b=[a[loc][0]+w*(a[loc][1]-a[loc][0]) if w!=1 else a[loc][1] for a in training]
 knots=b+(h*h-.25)*(c-b)/.75
 if np.diff(knots,axis=0).min()<=0:return None
 mid=knots.mean(1)
 z=np.empty_like(y)
 for j in range(2):
  q=knots[:,j];v=y[:,j]
  i=np.clip(np.searchsorted(q,v)-1,0,len(q)-2)
  z[:,j]=mid[i]+(v-q[i])*(mid[i+1]-mid[i])/(q[i+1]-q[i])
 if np.diff(z,axis=0).min()<=0:return None
 r=(z[2400:]-z[:-2400])/1200-1
 return dict(Gap=float(abs(z[:,0]-z[:,1]).max()),Individual=float(abs(r).max()),Pair=float(abs(r[:,0]-r[:,1]).max()))
def evaluate(f,old,code):
 a=decode(f,3)
 out=[]
 for i,r in enumerate(json.loads(f.with_suffix('.json').read_text())):
  x=old[14+2*i]
  h,e,s=x['h'],x['eps'],x['seed']
  assert (h,e,s)==(r['h'],r['eps'],r['seed'])
  B=x['B']
  v=r['estimate']
  w=[.8,1,1.25][code]
  u=t=None
  if B is not None and B>0 and v is not None:
   u=float(v*np.exp(.125*(.95/B-1)))
   t=float(u*w**1.5*np.exp(.125*.95/B*(w**-2-1)))
  good=bool(x['identified'] and x['readout'] and x['retention']>=.5 and x['charge']<.001 and x['energy']<=1e-5 and x['core'])
  row=dict(seed=s,h=h,eps=e,code=code,local=u,integrated=t,other=good)
  for label,amp,p in [('fixed',e,0),('local',u,2),('integrated',t,2)]:
   m=[measure(a[loc][i],loc,h,amp,p) if amp is not None else None for loc in locations]
   if label=='fixed':
    for loc,g in zip(locations,m):
     assert (g is not None)==(loc=='site' or x['readable'])
     if g:assert max(abs(val-x['pred'+loc+k]) for k,val in g.items())<1e-8
   gap=max(g['Gap'] for g in m) if all(m) else None
   rate=max(max(g['Individual'],g['Pair']) for g in m) if all(m) else None
   row[label+'Gap']=gap;row[label+'Rate']=rate
   row[label+'Pass']=good and gap is not None and gap<=.05 and rate<=.0005
  out.append(row)
 return out
def main():
 rows=[]
 for f in sorted(Path('results/1479').glob('*/*.out')):
  x=json.loads((Path('../../round1479/aperture/results')/f.parent.name/f.name).read_text())
  rows.extend(evaluate(f,x['rows'],int(f.stem.split('_')[4])))
 print(len(rows)//3,'of 24 batches')
 if not rows:return
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for e in [.003,.006,.01]:
  g={(r['seed'],r['code']):r for r in rows if r['eps']==e}
  for c in range(3):
   a=[r for (s,j),r in g.items() if j==c]
   pairs=[(r['localGap'],g[r['seed'],1]['localGap']) for r in a if (r['seed'],1) in g]
   print(e,c,len(a),len(pairs),sum(x>y for x,y in pairs if x is not None and y is not None))
   for label in ['fixed','local','integrated']:
    vals=[r[label+'Gap'] for r in a if r[label+'Gap'] is not None]
    print(label,len(vals),sum(r[label+'Pass'] for r in a),statistics.median(vals) if vals else None)
if __name__=='__main__':main()
