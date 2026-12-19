"""Only the predeclared γ=.032 arm; no need for later controls."""
from analyze import *
def primary():
 cfg=json.loads(Path('predictions.json').read_text())
 expected=json.loads(Path('absolute.json').read_text())
 assert expected==predictions()
 cases={i:read(i,cfg[i//2]) for i in range(8)}
 rows=[]
 checks=dict(drift=0,leak=0,continuity=0,charge=0)
 gamma=.032
 for i in range(8):
  c=expected[str(i)]
  for d,x in c.items():
   checks['leak']=max(checks['leak'],x['leak'])
   checks['drift']=max(checks['drift'],x['drift'])
   checks['continuity']=max(checks['continuity'],x['continuity'])
   y=cases[i][d]
   for r in y:
    checks['drift']=max(checks['drift'],r['drift'])
    checks['continuity']=max(checks['continuity'],r['continuity'])
    checks['charge']=max(checks['charge'],abs(x['Q']/r['Q']-1))
   for k in keys:
    p=1 if k=='gradient' else 2
    obs=y[1][k]-y[0][k]
    peak=max(abs(z[k]) for z in c.values())
    pred=x[k]*gamma**p
    rows.append(dict(case=i,d=int(d),key=k,eligible=abs(x[k])>.01*peak,pred=pred,obs=obs,relative=abs(obs/pred-1),scaled=abs((obs-pred)/peak/gamma**p),flip=obs*pred<0))
 summary={}
 for k in keys:
  e=[z for z in rows if z['key']==k]
  rel=[y['relative'] for y in e if y['eligible']]
  summary[k]=dict(count=len(e),eligible=len(rel),max_rel=max(rel),median_rel=statistics.median(y['relative'] for y in e),max_all=max(y['relative'] for y in e),max_scaled=max(y['scaled'] for y in e),eligible_fail=sum(x>=.005 for x in rel),scaled_fail=sum(y['scaled']>=.005 for y in e),flips=sum(y['flip'] for y in e))
 return dict(rows=rows,checks=checks,summary=summary,cases=cases)
if __name__=='__main__':
 out=primary()
 print(out['checks'],out['summary'])
 Path('primary.json').write_text(json.dumps(out,indent=2)+'\n')
