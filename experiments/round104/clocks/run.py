from forecast import *
import sys
def trap(x):return 1.6*(sum(x)-.5*(x[0]+x[-1]))
def analyze(c,r,data,key,count):
 a,p,m=data;v=c['target'];q=c['q'] if r==1 else c['q2']
 vacuum=phase(a[key])[:count]
 nu=slope(vacuum)
 def rel(u):return [-cmath.phase(x/y) for x,y in zip(u[key],a[key])][:count]
 x,y=rel(p),rel(m)
 even=[(s+t)*.5 for s,t in zip(x,y)]
 odd=[(s-t)*.5 for s,t in zip(x,y)]
 I=trap(a['P2'][:count])*c['strength']**2
 assert I>0 and nu>0
 expected=phase_forecast(r,q,nu,v,I)
 return dict(r=r,q=q,velocity=slope(a['w'][:count]),nu=nu,phase=even[-1],phase_slope=slope(even),lapse=even[-1]*(1-v**2)/(nu*I),pred=expected,integral=I,signal_min=min(abs(t/w[key][0]) for w in data for t in w[key][:count]),signed_peak=max(map(abs,odd)),action_variation=max(abs(t/w['A'][0]-1) for w in data for t in w['A'][:count]),step=max(abs(t-s) for t,s in zip(vacuum[1:],vacuum)))
def analyze_pair(c,trial,key,count):
 out=[analyze(c,r,p,key,count) for r,p in enumerate(zip(*trial),1)]
 a,b=out
 R=a['lapse']/b['lapse']
 Q=a['pred']['lapse']/b['pred']['lapse']
 bare=(a['phase']/a['nu'])/(b['phase']/b['nu'])
 return dict(components=out,ratio=R,raw_ratio=bare,prediction=Q,error=abs(Q/R-1),shared_minimax=match_error(R),universal=abs(R-1),limit_error=abs(R/rest()['ratio']-1))
def score(s):
 c,attempts,t=get(s)
 gap=max(abs(a-b) for a,b in zip(t[0][0]['w'],t[0][1]['w']))
 speed=max(abs(v-c['target']) for v in attempts[-1]['v'])
 r=dict(case=c,attempts=attempts,gap=gap,speed_error=speed)
 for key in ['wide','thin']:
  r[key]={n:analyze_pair(c,t,key,c['steps']//d+1) for n,d in [('mid',16),('end',8)]}
 return r
def summary(rows):
 out={}
 for key in ['wide','thin']:
  out[key]={}
  for time in ['mid','end']:
   vals=[r[key][time] for r in rows]
   def span(k):return [min(v[k] for v in vals),max(v[k] for v in vals)]
   comp=[v for pair in vals for v in pair['components']]
   e=[abs(y['pred']['phase']/y['phase']-1) for y in comp]
   out[key][time]=dict(n=len(vals),ratio=span('ratio'),raw_ratio=span('raw_ratio'),error=span('error'),max_minimax=span('shared_minimax'),ok10=sum(v['error']<=.10 for v in vals),ok20_common=sum(v['shared_minimax']<=.20 for v in vals),ok05_common=sum(v['shared_minimax']<=.05 for v in vals),phase_median_error=statistics.median(e),phase_max_error=max(e),max_signed=max(z['signed_peak'] for z in comp),min_signal=min(z['signal_min'] for z in comp),max_action_variation=max(z['action_variation'] for z in comp),max_step=max(z['step'] for z in comp))
 out['max_velocity_error']=max(d['speed_error'] for d in rows)
 out['max_vacuum_gap']=max(d['gap'] for d in rows)
 return out
if __name__=='__main__':
 verify()
 partial='--partial' in sys.argv
 rows=[]
 for s in settings():
  try:r=score(s)
  except FileNotFoundError:
   if partial:break
   raise
  rows.append(r)
  x=r['wide']['end']
  print(s['index'],s['name'],s['target'],*[f'{v:.6g}' for v in [r['speed_error'],x['ratio'],x['prediction'],x['error'],x['shared_minimax'],r['thin']['end']['ratio'],r['wide']['mid']['ratio']]])
 if rows:print(summary(rows[:12])['wide']['end'])
 if not partial:
  assert len(rows)==18
  out=dict(rows=rows,forecast=rest(),primary=summary(rows[:12]),extra=summary(rows[12:]))
  Path('results.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
