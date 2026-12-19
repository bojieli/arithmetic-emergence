from run import *
import csv,itertools
from scipy.interpolate import PchipInterpolator
s=Path('../../round1254/echo/score.py').read_text()
exec(s[s.index('def save('):s.index('@lru_cache')]+s[s.index('def signal('):s.index('def residual(')]+s[s.index('def score('):s.index('def analyze(')])
def measure(h,L,b):
 es={};checks=[]
 for u in [.8,1,1.2]:
  a=np.load(locate(u,h,L,b))['q']
  ref=np.load(locate(u,h,0,0))['q']
  t=a['t'];T=t+b*delay(t,L)
  assert abs(T[-1]-t[-1]-b*5.12)<1e-10
  for m in 'ab':
   p,x,s1,s2=signal(a,m,'positive');q,y,t1,t2=signal(ref,m,'positive')
   es[str(u)+m]=PchipInterpolator(q,ref['t'],extrapolate=False)(p)-T
   assert np.isfinite(es[str(u)+m]).all()
   checks.append(dict(h=h,L=L,b=b,m=m,u=u,amp=min(x,y),stepmin=min(s1,t1),stepmax=max(s2,t2),ret=min(min(z['inner']/z['non']) for z in (a,ref)),reference=min(min(z['inner']/z['non'][0]) for z in (a,ref)),drift=max(abs(a['total']/a['total'][0]-1))))
 return es,t,T,checks
def analyze(partial=False):
 rows=[];cs=[];summary=[]
 for h,L in itertools.product([1,.5],[4,100,259]):
  if partial and not all(locate(u,h,L,b).exists() for u,b in itertools.product([.8,1,1.2],[1,-1])):continue
  for b in [1,-1]:
   es,t,T,checks=measure(h,L,b)
   cs+=checks
   for start in [0,1300]:
    for x,y in itertools.combinations(['ideal']+list(es),2):
     e=es[y]-es.get(x,0.)
     z=score(t[2*start:],T[2*start:],e[2*start:])
     rows.append(dict(h=h,L=L,b=b,start=start,x=x,y=y,**z))
  c0=[c for c in cs if (c['h'],c['L'])==(h,L)]
  for start in [0,1300]:
   a=[r for r in rows if (r['h'],r['L'],r['start'])==(h,L,start)]
   rec=dict(h=h,L=L,start=start)
   for k,group in zip(['individual','pair'],[[r for r in a if r['x']=='ideal'],[r for r in a if r['x']!='ideal']]):
    z=max(group,key=lambda x:abs(x['peak']))
    rec[k]=abs(z['peak']);rec[k+'_x']=z['x'];rec[k+'_y']=z['y'];rec[k+'_b']=z['b']
    rec[k+'_age']=max(r['age'] for r in group);rec[k+'_end']=max(abs(r['final']) for r in group)
    rec[k+'_fail']=sum(abs(r['peak'])>500 or r['age']>.05 for r in group)
   rec.update(ret=min(min(r['ret'],r['reference']) for r in c0),amp=min(r['amp'] for r in c0),drift=max(r['drift'] for r in c0))
   summary.append(rec)
   print(h,L,start,*[round(rec[k],6) for k in ['individual','pair','individual_age','pair_age','ret','amp']])
 if not partial:
  save('scores',rows);save('checks',cs);save('summary',summary)
  assert len(rows)==504
  t=np.arange(0,1240.01,.01)
  save('drive',[dict(L=L,peak=drive(t,L).max(),integral=delay(t,L)[-1],L2=np.sqrt(np.trapezoid(drive(t,L)**2,t))) for L in [4,100,259]])
if __name__=='__main__':analyze(len(sys.argv)>1)
