import math,json
from pathlib import Path
cases=json.loads(Path('cases.json').read_text())
def analyze(i):
 c=cases[i]; L=c['n']
 obs={};scans={}
 for line in Path(f'packet{i}.txt').read_text().splitlines():
  a=line.split();t=int(a[1])
  if a[0]=='total':
   x=list(map(float,a[2:]))
   assert len(x)==10 and all(map(math.isfinite,x))
   obs[t]=x
  else:
   assert a[0]=='fit'
   side,d=map(int,a[2:4])
   b,e,r,h,j,k=map(float,a[4:])
   inner=math.hypot(r,h)
   v=dict(shift=d,raw=math.sqrt(max(0.,(e+b-2*r)/b)),residual=math.sqrt(max(0.,(e+b-2*inner)/b)),correlation=inner/math.sqrt(e*b),phase=math.atan2(h,r),ratio=k/j,J=k,Jref=j)
   scans.setdefault((t,side),[]).append(v)
 assert len(obs)==100 and len(scans)==14
 s0=obs[0]
 assert abs(s0[0]-250)<1e-6 and s0[6]>0
 raw={}
 for key,a in scans.items():
  t,side=key
  assert sorted(x['shift'] for x in a)==list(range(-50,51))
  assert 145<abs(round(obs[t][0]))<L/2-145
  z=min(a,key=lambda x:x['residual'])
  z['time']=t*.2;z['side']=side
  z['reference']=(1-2*side)*obs[t][0]*.2
  z['measured']=z['reference']+.2*z['shift']
  z['unshifted']=a[50]['residual']
  z['unaligned']=a[50]['raw']
  z['unshifted_phase']=a[50]['phase']
  raw[key]=z
 incoming=[x for (t,_),x in raw.items() if t<=400]
 outgoing=[x for (t,_),x in raw.items() if t>=3240]
 def tight(q):return all(x['residual']<=.01 and abs(x['ratio']-1)<=.01 for x in q)
 def speed(side):
  a,b=raw[3240,side],raw[3840,side]
  v=(b['reference']-a['reference'])/120
  j=(b['measured']-a['measured'])/120
  return dict(ref=v,measured=j,relative_error=abs(j/v-1))
 rates=[speed(k) for k in range(2)]
 peak=max(obs,key=lambda t:obs[t][8])
 impact=min(obs,key=lambda t:abs(obs[t][0]))
 def sample(t):
  x=obs[t]
  return dict(time=round(t*.2,2),ref_center=.2*x[0],resultant=x[1],relative_M=x[3]/s0[3],reference_M=x[4]/s0[3],
    residual=math.sqrt(x[5]/x[4]),action=x[6]/s0[6],single_action=x[7]/s0[7],central=x[8]/s0[3],reference_central=x[9]/s0[3])
 checks=dict(incoming=tight(incoming),encounter=obs[peak][8]>=5*s0[8] and obs[peak][8]>.2*s0[3],
  velocity=all(y['relative_error']<=.10 for y in rates),residual=all(x['residual']<=.20 for x in outgoing),
  correlation=all(x['correlation']>=.98 for x in outgoing),action=all(.9<=x['ratio']<=1.1 for x in outgoing),
  shift=all(abs(x['shift'])<50 for x in outgoing))
 return dict(amp=c['amp'],k=c['shift'],size=[c['m'],c['n']],rates=rates,checks=checks,passed=all(checks.values()),weak=tight(outgoing) and tight(incoming),
  launch=sample(0),peak=sample(peak),crossing=sample(impact),final=sample(3840),worst=max(x['residual'] for x in outgoing),
  minimum=min(x['correlation'] for x in outgoing),final_ratios=[raw[3840,i]['ratio'] for i in [0,1]],fits=list(raw.values()))
def main():
 r={i:analyze(i) for i in (0,1) if Path(f'packet{i}.txt').exists()}
 out=dict(runs=r)
 if 1 in r:out['passes']=r[0]['weak'] and r[1]['passed']
 for i,a in r.items():print(i,a['checks'],a['weak'],a['minimum'],a['worst'],a['final_ratios'])
 Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
