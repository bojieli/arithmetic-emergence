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
def key(r):return int(r['run']),float(r['h']),int(r['code']),int(r['seed']),float(r['eps'])
def vectors(y,h):
 a,b=[mapping(y,'observer',h,w) for w in [0,1]]
 d=a[:,0]-a[:,1];s=b[:,0]-b[:,1]-d
 return d,s,y.mean(1)
def slope(d,s):return float(-(s@d)/(s@s))
def project(v,t):return t*((v@t)/(t@t))
def cut(y):return int(np.searchsorted(y.mean(1),6000,side='right'))
def remove(y,h):
 d,s,t=vectors(y,h)
 r=s-project(s,t)
 w=slope(d-project(d,t),r)
 assert abs(np.linalg.lstsq(np.column_stack([s,t]),-d,rcond=None)[0][0]-w)<1e-6
 return float(np.clip(w,-9/27,391/27)),float(r@r/(s@s))
def compare(a,h,good):
 y=a['observer']
 p=y[:cut(y)]
 w=fit(p,h)
 v,power=remove(p,h) if w is not None else (None,None)
 row=dict(weight=w,adjusted=v,power=power)
 for tag,value in [('old',w),('new',v)]:
  z=metrics(a,h,value,True)
  for name,num in zip(['Gap','Late','Individual','Common','Rate'],z or [None]*5):
   row[tag+name]=num
  row[tag+'Pass']=bool(good and z and z[0]<=.05 and z[4]<=.0005)
 return row
def main():
 root=Path('../../round1517/prospective')
 table=root/'summary.csv'
 refs={(int(x['seed']),float(x['h']),float(x['eps'])):x for x in csv.DictReader(open(table))} if table.exists() else {}
 rows=[];seen=set();checks=[]
 for f in sorted((root/'results/1516').glob('*/*.out')):
  _,h,_,_,_,s=map(float,f.stem.split('_'))
  s=int(s)
  if (s,h,.012) not in refs:continue
  assert (s,h) not in seen
  seen.add((s,h))
  signals=np.fromfile(f,dtype='<f8').reshape(4,56401+56385,2)
  for e,y in zip([.002,.0045,.008,.012],signals,strict=True):
   r=refs[s,h,e]
   a=dict(site=y[:56401]*gains['site'][:2],observer=y[56401:]*gains['observer'][:2])
   row=compare(a,h,r['other']=='True')
   assert row['oldPass']==(r['prefixTimePass']=='True')
   for name in ['weight','Gap','Late','Individual','Common','Rate']:
    val=row['old'+name if name!='weight' else name]
    ref=r['prefixTime'+name if name!='weight' else name]
    assert bool(ref)==(val is not None)
    if ref:checks.append(abs(float(ref)-val))
   rows.append(dict(seed=s,h=h,eps=e,readout=r['observed']=='True',**row))
 assert max(checks,default=0)<1e-8
 print(len(seen),'of 24 batches',len(checks),'checks',max(checks,default=0))
 if not rows:return
 with open('summary.csv','w') as f:
  writer=csv.DictWriter(f,rows[0]);writer.writeheader();writer.writerows(rows)
 for h,e in sorted(set((r['h'],r['eps']) for r in rows)):
  g=[r for r in rows if (r['h'],r['eps'])==(h,e)]
  paired=[r for r in g if r['readout'] and r['oldIndividual'] is not None and r['newIndividual'] is not None]
  print(h,e,len(g),sum(r['oldPass'] for r in g),sum(r['newPass'] for r in g),[r['seed'] for r in g if r['oldPass'] and not r['newPass']],len(paired),sum(r['newIndividual']<r['oldIndividual'] for r in paired),*[statistics.median(r[k] for r in paired) if paired else None for k in ['oldIndividual','newIndividual','power']])
if __name__=='__main__':main()
