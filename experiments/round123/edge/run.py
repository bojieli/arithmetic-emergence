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
