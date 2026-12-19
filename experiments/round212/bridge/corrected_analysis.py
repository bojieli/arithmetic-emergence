from pathlib import Path
import json,statistics,math
def read(stem):return json.loads(Path(stem+'.json').read_text())
def rms(v):return math.sqrt(statistics.mean(x*x for x in v))
def load():
 settings=read('design')['cases'];continuum=read('corrected_input')['cases']
 lattice=read('lattice');inputs=read('inputs');coarse=read('coarse')
 def case(side,j,d):
  idx=next(i for i,x in enumerate(settings) if x['side']==side and x['scale']==4 and x['index']==j)
  return continuum[str(idx)][str(d)]
 def signals(side,ref,mode,j,d):
  c=case(side,j,d)
  base=case(side,0,d)
  a=coarse[j if j<=3 else j-3] if ref==1 else inputs[(5 if side==120 else 12)+j]
  if j==0:
   i=(10 if side==120 else 24)
   v=[lattice['cases'][str(i+k)][str(d)]['dv']*.032**2 for k in range(2)] if ref==2 else next(t['static'] for t in lattice['rows'] if t['side']==side and t['ref']==1 and t['d']==d)
  else:
   t=next(z for z in lattice['rows'] if z['side']==side and z['d']==d and z['match']==mode and z['ref']==ref and round(z['fraction']*5)==(j if j<=3 else j-3))
   assert abs(t['v']-a['v'])<1e-8
   v=t['active']
  return {k:dict(lattice=v[p]*(.05/a['amp'])**2,continuum=c[k],scale=abs(base[k])) for p,k in enumerate(('full','blend'))}
 rows=[];ratios=[];summary={};checks={}
 for side in (120,150):
  for mode in ('fraction','absolute'):
   for ref in (1,2):
    trials=[];D=[]
    for d in (-30,-24,24,30):
     z=signals(side,ref,mode,0,d)
     for j in ([0,1,2,3] if mode=='fraction' else [0,4,5,6]):
      p=signals(side,ref,mode,j,d)
      for k,y in p.items():
       delta=y['lattice']-y['continuum']
       trials.append(dict(side=side,mode=mode,ref=ref,j=j,d=d,law=k,delta=delta,error=abs(delta)/y['scale'],flip=y['lattice']*y['continuum']<0,**y))
      if j:
       def ratio(a):
        x=p['full'][a]/z['full'][a];y=p['blend'][a]/z['blend'][a]
        return x,y/x
       h,Q=ratio('lattice');g,P=ratio('continuum')
       D.append(dict(side=side,mode=mode,ref=ref,j=j,d=d,lattice=Q,continuum=P,error=abs(P-Q),small=min(abs(h),abs(g))<.05))
    def count(w):return dict(n=len(w),passed=sum(x['error']<.05 for x in w),max=max(x['error'] for x in w))
    rows+=trials;ratios+=D
    summary[f'{side}_{mode}_{ref}']=dict(rms=rms(x['error'] for x in trials),maximum=max(x['error'] for x in trials),flips=sum(x['flip'] for x in trials),D=count(D),retained=count([x for x in D if not x['small']]))
   checks[f'{side}_{mode}']=summary[f'{side}_{mode}_1']['rms']/summary[f'{side}_{mode}_2']['rms']
 worse=[]
 for x in rows:
  if x['ref']==1:continue
  y=next(z for z in rows if z['ref']==1 and all(z[k]==x[k] for k in ('side','mode','j','d','law')))
  if x['error']>=y['error']:worse.append(dict(**x,coarse_error=y['error']))
 checks['nonimproved']=len(worse);checks['comparisons']=len(rows)//2
 return dict(rows=rows,ratios=ratios,checks=checks,summary=summary,worse=worse)
if __name__=='__main__':
 d=load();print(d['checks'],d['summary'])
 Path('corrected_results.json').write_text(json.dumps(d,indent=2)+'\n')
