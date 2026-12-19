from reduce import *
from acquire import strengths
def trial(rows):
 pos=[q[1]/q[0] for q in rows]
 v=[q[2]/q[0] for q in rows[:-1]]
 x=[.5*(a+b) for a,b in zip(pos,pos[1:])]
 grad=statistics.mean(q[8]/q[0] for q in rows[:-2])
 # R150 uses legacy R131 normalization to compare with older records.
 gscale=-.001*.000782253198350689/(4*math.pi*.04*(25+.20890894205034952)*30**2)
 grad_ratio=.001*grad/gscale
 return dict(dv=v[-1]-v[0],dx=x[-1]-x[0],gradient_ratio=grad_ratio,gradient=grad,Q=rows[0][0],
   drift=max(abs(q[0]/rows[0][0]-1) for q in rows),continuity=max(abs((b-a)*5-t) for a,b,t in zip(pos,pos[1:],v)),
   cut=max(abs((q[2]-q[3])/q[0]) for q in rows),tail=max(abs(q[9]/q[0]) for q in rows))
keys=('dv','dx','gradient')
def read(idx,cfg):
 path=Path(f'packet{idx}.bin')
 z=list(struct.iter_unpack('<11d',path.read_bytes()))
 modes=[(d,m) for d in cfg['d'] for m in (1,0)]
 logs=path.with_suffix('.log').read_text().splitlines()
 measured=[(int(s.split()[1])//5,int(s.split()[2])) for s in logs if s.startswith('trial ')]
 assert len(z)==42*len(modes) and measured==modes
 return {str(d):[trial(z[42*(2*j+1):42*(2*j+2)]),trial(z[84*j:84*j+42])] for j,d in enumerate(cfg['d'])}
def analyze():
 cfg=json.loads(Path('predictions.json').read_text())
 expected=json.loads(Path('absolute.json').read_text())
 assert expected==predictions()
 cases={i:read(i,cfg[(i%8)//2]) for i in range(40)}
 rows=[]
 checks=dict(drift=0,leak=0,continuity=0,charge=0,null=0,symmetry=0)
 for i in range(8):
  c=expected[str(i)]
  for d,x in c.items():
   checks['leak']=max(checks['leak'],x['leak'])
   checks['drift']=max(checks['drift'],x['drift'])
   checks['continuity']=max(checks['continuity'],x['continuity'])
   for j,gamma in enumerate(strengths):
    y=cases[8*j+i][d]
    for r in y:
     checks['drift']=max(checks['drift'],r['drift'])
     checks['continuity']=max(checks['continuity'],r['continuity'])
     checks['charge']=max(checks['charge'],abs(x['Q']/r['Q']-1))
   for k in keys:
    p=1 if k=='gradient' else 2
    obs=[cases[8*j+i][d][1][k]-cases[8*j+i][d][0][k] for j in range(len(strengths))]
    checks['null']=max(checks['null'],abs(obs[2]))
    checks['symmetry']=max(checks['symmetry'],abs(obs[3]-(-1)**p*obs[0]))
    peak=max(abs(z[k]) for z in c.values())
    errors=[]
    for j,gamma in enumerate(strengths):
     if gamma==0:continue
     pred=x[k]*gamma**p
     errors.append(dict(gamma=gamma,pred=pred,obs=obs[j],relative=abs(obs[j]/pred-1),scaled=abs((obs[j]-pred)/peak/gamma**p),flip=obs[j]*pred<0))
    ratio=obs[1]/obs[0]
    rows.append(dict(case=i,d=int(d),key=k,ratio=ratio,ratio_error=abs(ratio*4**p-1),eligible=abs(x[k])>.01*peak,errors=errors))
 summary={}
 for k in keys:
  w=[z for z in rows if z['key']==k]
  a=[r['ratio_error'] for r in w if r['eligible']]
  summary[k]={'count':len(w),'eligible':len(a),'ratio_max':max(a),'ratio_fails':sum(x>=.005 for x in a)}
  for j,gamma in enumerate(g for g in strengths if g):
   e=[r['errors'][j] for r in w]
   rel=[y['relative'] for r,y in zip(w,e) if r['eligible']]
   summary[k][str(gamma)]=dict(max_rel=max(rel),median_rel=statistics.median(rel),max_scaled=max(y['scaled'] for y in e),eligible_fail=sum(x>=.005 for x in rel),scaled_fail=sum(y['scaled']>=.005 for y in e),flips=sum(y['flip'] for y in e))
 return dict(rows=rows,checks=checks,summary=summary,cases=cases)
if __name__=='__main__':
 out=analyze()
 print(out['checks'],out['summary'])
 Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
