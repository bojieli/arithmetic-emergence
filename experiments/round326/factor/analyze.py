from pathlib import Path
import math,json,statistics
def rms(x):
 return math.sqrt(statistics.mean(t*t for t in x))
def stats(x):
 v=list(x);return dict(n=len(v),rms=rms(v),max=max(map(abs,v)))
def cross(c,m):
 a,b,e,f=[math.fsum(c[k][j] for j in m) for k in ('II','IS','SI','SS')]
 return a*f/b/e-1
pred=json.loads(Path('predictions.json').read_text())
obs=json.loads(Path('observations.json').read_text())
out=[];missing=[];invalid=[]
for p in pred['rows']:
 key=p['study'],str(p['i']),str(p['d'])
 x=obs[key[0]].get(key[1],{}).get(key[2])
 if x is None:missing.append(key);continue
 c=x['channels'];v=sum(p['modes'])
 try:
  D=cross(c,[0,1,2]);D0=cross(c,[0]);B=x['blend']/x['full']/p['scalar']-1
  contrib=[D-cross(c,[0,k]) for k in (2,1)]
  assert all(map(math.isfinite,[D,D0,B]+contrib))
 except (ZeroDivisionError,AssertionError):
  invalid.append(key);continue
 out.append(dict(**p,D=D,D0=D0,B=B,forecast=v,contrib=contrib,relative=D/v-1))
summary={};checks=dict(quad=pred['quad'],missing=missing,invalid=invalid)
idx={(x['study'],x['f'],x['j'],x['d'],x['L']):x for x in out}
for study,L in sorted({(x['study'],x['L']) for x in out}):
 a=[x for x in out if (x['study'],x['L'])==(study,L)]
 s={k:stats(x[k] for x in a) for k in ('relative','B','D','D0')}
 s.update(analytic=stats(x['D']-x['forecast'] for x in a),signs=sum(x['D']*x['forecast']<0 for x in a),
          ratio=s['D0']['rms']/s['D']['rms'],contributions=[stats(x['contrib'][j]/x['modes'][j]-1 for x in a) for j in (0,1)])
 b=[idx.get((study,x['f'],x['j'],x['d'],L//2)) for x in a]
 if all(b):
  s['order']=math.log2(rms(x['D0'] for x in b)/s['D0']['rms'])
  for k in ('D','B'):
   score={q:stats(x[k]-f*y[k] for x,y in zip(a,b)) for q,f in [('zero',0),('constant',1),('extrapolate',.25)]}
   score['gain']=min(score[q]['rms'] for q in ('zero','constant'))/score['extrapolate']['rms']
   s['compare_'+k]=score
 print(study,L,len(a),s['relative']['max'],s['ratio'],s.get('order'),s.get('compare_B',{}).get('gain'),s.get('compare_D',{}).get('gain'))
 summary[f'{study}_{L}']=s
Path('results.json').write_text(json.dumps(dict(rows=out,summary=summary,checks=checks),indent=2)+'\n')
