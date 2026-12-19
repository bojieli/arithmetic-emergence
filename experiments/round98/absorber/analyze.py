from pathlib import Path
import json
def rows(name):
 return {(a,b,t):dict(total=x,core=y,peak=z,radial=r,axial=w) for n,b,a,t,r,w,x,y,z in (map(float,l.split()) for l in Path(name+'.txt').read_text().splitlines())}
a,b,d=[rows(w) for w in ('sweep','refine','duration')]
coarse=min((v['total'],s) for (r,s,t),v in a.items() if r==20 and t==904)
r96=[list(map(float,l.split())) for l in Path('../../round96/core/packet0.txt').read_text().splitlines() if not l.startswith('profile')]
actual=r96[-1][24]/r96[0][24]
best=min((v['core'],s) for (r,s,t),v in d.items() if r==20 and t==1808 and v['total']<.3 and v['peak']<.25 and all(abs(d[r,s,113][k]-d[0,0,113][k])<.01 for k in ['core','peak']))
v=dict(actual=actual,error=abs(actual-b[35,2,904]['total']),convergence=max(abs(x['total']-a[k]['total']) for k,x in b.items()),forecast_near=b[22,2,904],minimum=coarse,selected=best,forecast_long=d[20,best[1],1808],forecast_mid=d[20,best[1],904])
v['passes']=v['error']<.03 and v['convergence']<.01
Path('results.json').write_text(json.dumps(v,indent=2)+'\n')
print(v)
