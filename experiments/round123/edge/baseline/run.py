from forecast import *
import sys
def dif(a,b):return [x-y for x,y in zip(a,b)]
def odd(a,b):return [.5*(x-y) for x,y in zip(a,b)]
def even(a,b):return [.5*(x+y) for x,y in zip(a,b)]
def beat(a,b):return [2*x-y for x,y in zip(a,b)]
def measure(d):
 ref,a,b=d
 obs=dict(speed=slope(ref['w']),action=max(abs(t/y['A'][0]-1) for y in d for t in y['A']),vacuum_x=max(map(abs,ref['x'])))
 traces={};common={}
 for k in ('x','w','wide','thin'):
  if k in ('x','w'):
   x=dif(a[k],ref[k]);y=dif(b[k],ref[k])
  else:
   def angle(t):return [-cmath.phase(u/v) for u,v in zip(t[k],ref[k])]
   x=angle(a);y=angle(b)
   assert max(map(abs,x+y))<.2
   obs[k+'_min']=min(abs(t/g[k][0]) for g in d for t in g[k])
   obs[k+'_step']=max(abs(t-s) for g in d for f in [phase(g[k])] for t,s in zip(f[1:],f))
  traces[k]=odd(x,y);common[k]=even(x,y)
 return dict(checks=obs,odd=traces,even=common)
def summarize(traces,f):
 B=bend(traces['x']);X=traces['x'][-1];W=traces['w'][-1];P=traces['wide'][-1];L=traces['thin'][-1]
 return dict(phase=P,thin=L,phase_rate=slope(traces['wide']),bend=B,x=X,w=W,speed=slope(traces['w']),w_bend=bend(traces['w']),clock_coefficient=-P/(f['I']*f['omega']),proper_coefficient=-P/(f['phase']['proper']/-.001),force_coefficient=B/f['unit'],cosine_coefficient=.001*B/f['bend']['cosine'])
def score_one(c):
 datasets=[[read(x) for x in group] for group in triplets(c)]
 comp=[]
 for r in (1,2):
  d0,d1=[[w[r-1] for w in trio] for trio in datasets]
  f=forecast(c,d0[0],r)
  thin=forecast(c,d0[0],r,'thin')
  f['thin']=thin['phase'];f['thin_nu']=thin['nu']
  a=measure(d0);b=measure(d1)
  traces=dict(direct=a['odd'],control=b['odd'],difference={k:dif(a['odd'][k],b['odd'][k]) for k in a['odd']})
  values={k:summarize(t,f) for k,t in traces.items()}
  comp.append(dict(r=r,pred=f,values=values,traces=traces,checks=dict(direct=a['checks'],control=b['checks']),even_direct=a['even'],even_control=b['even']))
 one,two=comp
 relation={k:beat(one['traces'][k]['wide'],two['traces'][k]['wide']) for k in one['traces']}
 prediction={k:2*a-two['pred']['phase'][k] for k,a in one['pred']['phase'].items()}
 return dict(case=c,components=comp,beat=relation,predicted_beat=prediction)
def error(a,b):
 z=[abs(x/y-1) for x,y in zip(a,b)]
 return dict(n=len(a),sign=sum(x*y>0 for x,y in zip(a,b)),median=statistics.median(z),maximum=max(z),worst=z.index(max(z)),passes1=sum(x<=.01 for x in z),passes5=sum(x<=.05 for x in z),passes20=sum(x<=.20 for x in z),norm=sum(map(abs,dif(a,b)))/sum(map(abs,b)))
def span(a):return [min(a),max(a)]
def aggregate(rows):
 entries=[item for r in rows for item in r['components']]
 out={}
 for tag in ('direct','difference'):
  o={}
  for k in ('phase','thin','bend','x'):
   o[k]={key:error([e['pred'][k][key] for e in entries],[e['values'][tag][k] for e in entries]) for key in entries[0]['pred'][k]}
  o['beat']={key:error([r['predicted_beat'][key] for r in rows],[r['beat'][tag][-1] for r in rows]) for key in rows[0]['predicted_beat']}
  o['coefficients']={}
  for key in ['clock_coefficient','proper_coefficient','force_coefficient','cosine_coefficient']:
   ratios=[];a=[]
   for r in rows:
    x,y=[e['values'][tag][key] for e in r['components']]
    a.extend([x,y]);ratios.append(x/y)
   err=[abs(R-1)/(R+1) if R>0 else float(1) for R in ratios]
   o['coefficients'][key]=dict(ratios=ratios,span=span(a),paired_worst=max(err),paired5=sum(v<=.05 for v in err),global_minimax=(max(a)-min(a))/(max(a)+min(a)) if min(a)>0 else 1)
  o['joint']=all(o[k]['gradient']['passes20']==len(entries) for k in ('phase','bend'))
  out[tag]=o
 out['leakage']={k:max(abs(e['values']['control'][k]/e['values']['direct'][k]) for e in entries) for k in ('phase','thin','bend')}
 out['checks']=dict(speed_gap=max(abs(e['checks']['direct']['speed']-r['case']['target']) for r in rows for e in r['components']),action=max(e['checks']['direct']['action'] for e in entries),min_wide=min(e['checks']['direct']['wide_min'] for e in entries),min_thin=min(e['checks']['direct']['thin_min'] for e in entries),speed_change=span([e['values']['direct']['speed'] for e in entries]),vacuum_x=max(e['checks']['direct']['vacuum_x'] for e in entries))
 return out
def score(partial=False):
 verify();rows=[]
 for c in settings():
  try:rows.append(score_one(c))
  except FileNotFoundError:
   if partial:break
   raise
 out=dict(rows=rows)
 if rows:out['primary']=aggregate(rows[:12])
 if len(rows)>12:out['controls']=aggregate(rows[12:])
 return out
if __name__=='__main__':
 partial='--partial' in sys.argv
 d=score(partial)
 for r in d['rows']:
  q=r['case']
  for x in r['components']:
   a=x['values']['direct'];b=x['pred']
   print(q['index'],x['r'],q['target'],*[f'{v:.6g}' for v in [a['phase']*1e6,a['bend']*1e5,a['clock_coefficient']*1000,a['force_coefficient']*1000,a['cosine_coefficient']*1000,x['values']['control']['phase']*1e6]])
 if d['rows']:
  for k in ['phase','bend']:print(k,d['primary']['direct'][k]['gradient'])
 if not partial:
  assert len(d['rows'])==18
  Path('results.json').write_text(json.dumps(d,indent=2,allow_nan=False)+'\n')
