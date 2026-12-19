from forecast import *
import sys
def measure_triplet(c,ids,nonlinear):
 ref,p,m=map(load,ids)
 def series(i):
  return [[(x[i]+y[i])*.5-z[i] for x,y,z in zip(p,m,ref)],[(x[i]-y[i])*.5 for x,y in zip(p,m)]]
 dx,dx_odd=series(8);dw,dw_odd=series(10)
 B=-bend(dx)
 obs=dict(B=B,signed=-bend(dx_odd),X=dx[-1],W=dw[-1],signedW=slope(dw_odd),speed_shift=slope(dw),vacuum_speed=slope([x[10] for x in ref]),vacuum_max_x=max(abs(x[8]) for x in ref),action_variation=max(abs(x[7]/y[0][7]-1) for y in (ref,p,m) for x in y))
 if nonlinear:
  e,s=series(4)
  obs['B_energy']=-bend(e)
  obs['signed_energy']=-bend(s)
  obs['energy_variation']=max(abs(x[3]/y[0][3]-1) for y in (ref,p,m) for x in y)
 else:
  def wave(row):return complex(*row[3:5])
  def phase_trace(w):return [-cmath.phase(wave(x)/wave(y)) for x,y in zip(w,ref)]
  a,b=phase_trace(p),phase_trace(m)
  z=[.5*(x+y) for x,y in zip(a,b)]
  obs['phase']=z[-1];obs['phase_rate']=slope(z)
  obs['signed_phase_peak']=max(abs(.5*(x-y)) for x,y in zip(a,b))
  obs['projection_min']=min(abs(wave(x)/wave(y[0])) for y in (ref,p,m) for x in y)
  obs['vacuum_w']=[x[10] for x in ref]
  obs['outward']=[-t for t in dx]
 return obs
def summarize(rows):
 r={}
 for key in ['T','Tc']:
  r[key]={}
  for model in ['metric','dispersion','absolute']:
   e=[a['error'][key][model] for a in rows]
   r[key][model]=dict(n=len(e),median=statistics.median(e),maximum=max(e),mean=mean(e),passes=sum(v<=.2 for v in e))
 return r
def comparisons(data):
 out=[]
 for i,a in enumerate(data):
  for b in data[i+1:]:
   if any(a[k]!=b[k] for k in ('tag','target','width')):continue
   x,y=(a,b)
   if a['r']==b['r']:
    key='branch'
    if x['branch']!='low':x,y=y,x
   elif a['branch']==b['branch']:
    key='harmonic'
    if x['r']!=1:x,y=y,x
   else:continue
   ratios={k:(x['B']/x[k])/(y['B']/y[k]) for k in ('T','Tc')}
   ratios['raw']=x['B']/y['B'];ratios['dispersion']=x['polar']/y['polar']
   out.append(dict(pair=key,first=x['index'],second=y['index'],tag=x['tag'],ratio=ratios,speed_gap=abs(x['vacuum_speed']-y['vacuum_speed']),path_gap=max(abs(t-u) for t,u in zip(x['vacuum_w'],y['vacuum_w']))))
 return out
def score(partial=False):
 check()
 data=[];checks=[]
 for s in settings():
  try:
   config,attempts=vacuum(s)
   f=forecast(config,load(config['i']))
   ids=measure(config)
   obs=measure_triplet(config,ids,False)
   row=dict(config,ids=ids,attempts=attempts,**f,**obs)
   row['prediction']=predict(f,data[0] if data else row)
   row['error']={k:{m:abs(v/row['B']-1) for m,v in models.items()} for k,models in row['prediction'].items()}
   row['match']=abs(row['vacuum_speed']-s['target'])<=.0002
   data.append(row)
  except FileNotFoundError:
   if partial:break
   raise
 for d in data[:4]:
  try:
   ids=measure(d,True)
   c=measure_triplet(d,ids,True)
   checks.append(dict(index=d['index'],ids=ids,relative=c['B']/d['B']-1,energy_relative=c['B_energy']/d['B']-1,**c))
  except FileNotFoundError:
   if partial:break
   raise
 result=dict(data=data,nonlinear=checks,pairs=comparisons(data))
 for tag in ('primary','offset','volume'):
  selected=[a for a in data[1:] if a['tag']==tag]
  if selected:result[tag]=summarize(selected)
 return result
if __name__=='__main__':
 partial='--partial' in sys.argv;res=score(partial)
 for r in res['data']:
  print(r['index'],r['r'],r['branch'],*[f'{x:.5g}' for x in (r['target'],r['width'],r['q'],r['vacuum_speed'],r['B']*1.e7,r['B']/r['T']*1e5,r['polar']*1e5,r['error']['T']['metric'],r['error']['T']['dispersion'])])
 if 'primary' in res:print(json.dumps(res['primary']['T'],indent=2))
 if not partial:
  assert len(res['data'])==44 and len(res['nonlinear'])==4
  Path('results.json').write_text(json.dumps(res,indent=2,allow_nan=False)+'\n')
