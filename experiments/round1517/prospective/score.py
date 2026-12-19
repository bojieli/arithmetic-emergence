from pathlib import Path
import numpy as np,csv,json,statistics,sys
base=Path('../../round1480/profile')
sys.path.insert(0,str(base))
from score import gains,decode,training,locations,measure
def mapping(y,loc,h,w,elapsed=False):
 c,b=[t[loc][0]+w*(t[loc][1]-t[loc][0]) for t in training]
 knots=b+(h*h-.25)*(c-b)/.75
 if np.diff(knots,axis=0).min()<=0:return None
 mid=np.arange(len(knots)) if elapsed else knots.mean(1)
 z=np.empty_like(y)
 for j in range(2):
  q=knots[:,j];v=y[:,j]
  i=np.clip(np.searchsorted(q,v)-1,0,len(q)-2)
  z[:,j]=mid[i]+(v-q[i])*(mid[i+1]-mid[i])/(q[i+1]-q[i])
 if np.diff(z,axis=0).min()<=0:return None
 return z
def fit(y,h):
 if not np.isfinite(y).all() or len(y)<2:return None
 a,b=[mapping(y,'observer',h,w) for w in [0,1]]
 if a is None or b is None:return None
 d=a[:,0]-a[:,1];s=b[:,0]-b[:,1]-d
 if s@s<1e-18:return None
 return float(np.clip(-(s@d)/(s@s),-9/27,391/27))
def metrics(a,h,w,elapsed):
 if w is None:return None
 gap=late=individual=common=rate=0.
 for loc,y in a.items():
  if not np.isfinite(y).all():return None
  z=mapping(y,loc,h,w,elapsed)
  if z is None:return None
  err=z-.5*np.arange(len(z))[:,None]
  d=abs(z[:,0]-z[:,1]);c=abs(err.mean(1));m=abs(err).max(1)
  assert abs(c+d*.5-m).max()<1e-9
  gap=max(gap,float(d.max()))
  late=max(late,float(d[12021:].max()))
  individual=max(individual,float(m[12021:].max()))
  common=max(common,float(c[12021:].max()))
  r=(z[2400:]-z[:-2400])/1200-1
  rate=max(rate,float(abs(r).max()),float(abs(r[:,0]-r[:,1]).max()))
 return gap,late,individual,common,rate
def evaluate(f,parent,amps):
 orig=json.loads(parent.read_text())['rows']
 meta=json.loads(f.with_suffix('.json').read_text())
 signals=np.fromfile(f,dtype='<f8').reshape(4,56401+56385,2)
 rows=[]
 for i,(e,m,y) in enumerate(zip(amps,meta,signals,strict=True)):
  x=orig[13+2*i]
  assert x['eps']==e and x['noise']==1e-5 and x['stop']==29400
  h=x['h'];site=y[:56401]
  rates=(site[2400:]-site[:-2400])/1200-1
  for value,tag in zip([abs(rates[:,0]).max(),abs(rates[:,1]).max(),abs(rates[:,0]-rates[:,1]).max()],['ordinary','central','firstpair']):
   assert abs(value-x[tag])<1e-8
  identified=bool(m['lam'] is not None and abs(m['lam']-1)<.01 and m['B'] is not None and m['B']>0 and abs(np.sqrt(m['B']/x['truthB'])-1)<.01)
  good=bool(identified and m['readout'] and x['retention']>=.5 and x['charge']<.001 and x['energy']<=1e-5 and x['core'])
  a=dict(site=site*gains['site'][:2],observer=y[56401:]*gains['observer'][:2])
  obs=a['observer']
  w=fit(obs[:np.searchsorted(obs.mean(1),6000,side='right')],h)
  row=dict(h=h,seed=x['seed'],eps=e,weight=w,identified=identified,wrong=m['accepted'] and not m['exact'],graph=m['inferred'],observed=m['readout'],other=good)
  for tag,v in [('fixed',1),('prefix',w)]:
   for elapsed in [False,True]:
    z=metrics(a,h,v,elapsed)
    label=tag+('Time' if elapsed else 'Mid')
    for name,val in zip(['Gap','Late','Individual','Common','Rate'],z or [None]*5):
     row[label+name]=val
    row[label+'Pass']=bool(good and z and z[0]<=.05 and z[4]<=.0005)
  rows.append(row)
 return rows
def main():
 rows=[];seen=set()
 for f in sorted(Path('results/1516').glob('*/*.out')):
  source=Path('../../round1516/transfer/results')/f.parent.name/f.name
  g=evaluate(f,source,[.002,.0045,.008,.012])
  h,s=g[0]['h'],g[0]['seed']
  assert (h,s) not in seen and 3701<=s<=3708 and h in [2/3,.4,1/3]
  seen.add((h,s));rows.extend(g)
 print(len(seen),'of 24 batches')
 if not rows:return
 with open('summary.csv','w') as f:
  writer=csv.DictWriter(f,rows[0]);writer.writeheader();writer.writerows(rows)
 for h in sorted(set(r['h'] for r in rows)):
  for e in [.002,.0045,.008,.012]:
   g=[r for r in rows if r['h']==h and r['eps']==e]
   errs=[r['prefixTimeIndividual'] for r in g if r['prefixTimeIndividual'] is not None]
   print(h,e,len(g),*[sum(r[k] for r in g) for k in ['wrong','graph','observed','other','fixedTimePass','prefixTimePass']],statistics.median(errs) if errs else None)
  for s in range(3701,3709):
   d={r['eps']:r for r in rows if r['h']==h and r['seed']==s}
   if not d:continue
   for e in [.008,.012]:
    d[e]['paired']=all(d[j]['prefixTimeIndividual'] is not None for j in [.008,.012])
  paired=[[r['prefixTimeIndividual'] for r in rows if r['h']==h and r['eps']==e and r['paired']] for e in [.008,.012]]
  print(h,'paired strong',len(paired[0]),*[statistics.median(p) if p else None for p in paired])
if __name__=='__main__':main()
