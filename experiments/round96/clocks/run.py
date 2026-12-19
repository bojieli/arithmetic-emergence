from forecast import *
import sys
def avg(a,b):return [.5*(x+y) for x,y in zip(a,b)]
def contrast(a,b):return [.5*(x-y) for x,y in zip(a,b)]
def minus(a,b):return [x-y for x,y in zip(a,b)]
def beat(a,b):return 2*a-b
def relation(a,b):return [beat(x,y) for x,y in zip(a,b)]
def shift(raw,name,axis):
 r,p,m=raw
 even=minus(avg(p[name],m[name]),r[name])
 signed=contrast(p[name],m[name])
 return dict(even=even,signed=signed,speed=slope(even),bend=slope(even[-11:])-slope(even[:11]),end=even[-1])
def phase_measure(data,key,delta):
 x,y,z=data
 a=phase(x[key])
 def residual(g):return [-cmath.phase(p/q) for p,q in zip(g[key],x[key])]
 p,m=residual(y),residual(z)
 assert max(map(abs,p+m))<.1
 f=avg(p,m);odd=contrast(p,m)
 derivative=[-(b/q).imag for b,q in zip(x['d'+key],x[key])]
 tracked=[v+j*d for v,j,d in zip(f,derivative,delta)]
 return dict(nu=slope(a),vacuum=a,phase=f,odd=odd,derivative=derivative,tracked=tracked,fixed=f[-1],shifted=tracked[-1],rate=slope(f),signed_peak=max(map(abs,odd)),min_amp=min(abs(t/g[key][0]) for g in data for t in g[key]))
def score_one(s,cal=None):
 c,attempts,data=get(s)
 components=[]
 for r,traces in enumerate(zip(*data),1):
  t=templates(c,r,traces[0])
  comp=dict(r=r,template=t,action_drift=max(abs(v/x['A'][0]-1) for x in traces for v in x['A']),speed=slope(traces[0]['w']),W=shift(traces,'w',2),X=shift(traces,'x',1))
  components.append(comp)
 delta=avg(*(x['W']['even'] for x in components))
 predicted_delta=avg(*(x['template']['path'] for x in components))
 v=c['target']
 for comp,traces in zip(components,zip(*data)):
  t=comp['template']
  for key in ['wide','thin']:
   g=phase_measure(traces,key,delta)
   g['inferred_metric']=g['fixed']*(1-v*v)/(t['integral'][-1]*g['nu'])
   g['inferred_scale']=g['fixed']/t['ray']
   if cal is None:cal=dict(a=g['inferred_metric'],b=g['inferred_scale'])
   g['pred']=predict(t,v,g['nu'],delta[-1],predicted_delta[-1],cal['a'],cal['b'])
   comp[key]=g
 clock={}
 for key in ['wide','thin']:
  a,b=(x[key] for x in components)
  q={k:beat(a[k],b[k]) for k in ['nu','fixed','shifted','rate']}
  q.update({k:relation(a[k],b[k]) for k in ['vacuum','phase','tracked','odd']})
  q['signed_peak']=max(map(abs,q['odd']))
  q['pred']={k:{p:beat(a['pred'][k][p],b['pred'][k][p]) for p in a['pred'][k]} for k in ['fixed','shifted']}
  clock[key]=q
 pathgap=max(abs(a-b) for a,b in zip(*(x['w'] for x in data[0])))
 return dict(case=c,attempts=attempts,components=components,clock=clock,cal=cal,delta=delta,raypath=predicted_delta,pathgap=pathgap,matched=max(abs(x['speed']-v) for x in components)<=.00025)
def stats(rows):
 result={}
 for key in ['wide','thin']:
  result[key]={}
  for mode in ['fixed','shifted']:
   values={}
   for model in rows[0]['clock'][key]['pred'][mode]:
    y=[r['clock'][key][mode] for r in rows]
    p=[r['clock'][key]['pred'][mode][model] for r in rows]
    errors=[abs(a-b) for a,b in zip(p,y)]
    sign=sum(a*b>0 for a,b in zip(p,y));norm=sum(errors)/sum(map(abs,y))
    values[model]=dict(n=len(rows),sign=sign,median=statistics.median(errors),maximum=max(errors),normalized=norm,passed=norm<.2 and sign==len(rows))
   result[key][mode]=values
 return result
def score(partial=False):
 verify();rows=[]
 for s in settings():
  try:r=score_one(s,rows[0]['cal'] if rows else None)
  except FileNotFoundError:
   if partial:break
   raise
  rows.append(r)
 result=dict(rows=rows)
 if len(rows)>1:result['primary']=stats(rows[1:16])
 if len(rows)>16:result['controls']=stats(rows[16:])
 return result
if __name__=='__main__':
 partial='--partial' in sys.argv
 d=score(partial)
 for r in d['rows']:
  c=r['case'];q=r['clock']['wide']
  print(c['index'],c['pair'],r['matched'],*[f'{v:.5g}' for v in [q['nu'],q['fixed']*1e6,*[p*1e6 for p in q['pred']['fixed'].values()],q['shifted']*1e6,r['delta'][-1]*1e6,r['raypath'][-1]*1e6]])
 if 'primary' in d:
  print('cal',d['rows'][0]['cal'])
  for key,t in d['primary']['wide'].items():print(key,{k:(v['sign'],round(v['normalized'],4)) for k,v in t.items()})
 if not partial:
  assert len(d['rows'])==24
  Path('results.json').write_text(json.dumps(d,indent=2,allow_nan=False)+'\n')
