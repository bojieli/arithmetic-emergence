from math import *
from pathlib import Path
from audit import audit
import json
def read(f,n):
 d=[];profiles={}
 for l in Path(f).read_text().splitlines():
  v=l.split()
  if v[0]=='profile':
   assert len(v)==6861
   profiles[int(v[1])]=list(map(float,v[2:]))
  else:
   a=list(map(float,v)); assert len(a)==n and all(map(isfinite,a))
   assert a[1]==8*len(d)
   d.append(a)
 assert len(d)==905
 if n>26:
  assert sorted(profiles)==list(range(0,7233,1808))
  for i,a in profiles.items():
   b=d[i//8]
   assert abs(sum(a)/b[27]-1)<1e-11
   for k,j in [(28,3616 if i>=3616 else 0),(29,0)]:
    g=profiles[j]
    assert abs(fsum(sqrt(x*y) for x,y in zip(a,g))/sqrt(fsum(a)*fsum(g))-b[k])<1e-11
 return d
def pos(d,L=200):
 p=[d[0][3]]
 for a,b in zip(d,d[1:]):p.append(p[-1]+remainder(b[3]-a[3],L))
 return p
def sig(a):return hypot(*a[4:6])
def sample(d,i,p):
 a,b=d[i],d[0]
 return dict(time=round(.2*a[1],3),pos=p[i],signal=sig(a)/sig(b),J=a[24]/b[24],core=a[25]/b[24],shape=a[28] if len(a)>26 else None,vs_launch=a[29] if len(a)>26 else None,transverse=sqrt(a[18]/a[16]*b[16]/b[18]),axial=sqrt(a[21]/a[16]*b[16]/b[21]),M=a[16]/b[16],inside=a[19]/a[16],inner=a[23]/a[16],harmonic=a[20]/a[16],V=(a[16]/b[16])**2*b[17]/a[17],resultant=a[22]/a[16],excess=a[8]/b[8])
def interval(d,p,a,b,case):
 r=d[a:b+1]
 q=d[0][24]
 drift=max(abs(remainder(p[i]+.32*i,200)) for i in range(a,b+1))
 margin=None if case==5 else (70 if case==3 else 60)-drift-19
 valid=(margin is None or margin>0) and not (case==2 and a<452<=b)
 net=[(y[26]+x[25]-y[25])/q for x,y in zip(r,r[1:])]
 return dict(start=a*8,end=b*8,core_min=min(x[25]/q for x in r),peak_min=min(sig(x)/sig(d[0]) for x in r),shape_min=min(x[28] for x in r),velocity=(p[b]-p[a])/(1.6*(b-a)),margin=margin,valid=valid,source=fsum(x[26] for x in r[1:])/q,net=fsum(net) if valid else None,abs_cycle_sum=fsum(map(abs,net)) if valid else None)
def compare(a,b,n):
 return dict(core=max(abs(x[25]/a[0][24]-y[25]/b[0][24]) for x,y in zip(a[:n+1],b)),signal=max(abs(sig(x)/sig(a[0])-sig(y)/sig(b[0])) for x,y in zip(a[:n+1],b)))
def analysis(d,i):
 p=pos(d)
 out=dict(samples=[sample(d,j,p) for j in range(0,905,226)],quarter=[interval(d,p,j,j+226,i) for j in range(0,904,226)])
 a=out['quarter'][-1]
 checks=dict(action=a['core_min']>=.6,peak=a['peak_min']>=.75,shape=a['shape_min']>=.975,velocity=abs(a['velocity']/cases[i]['speed']-1)<=.1,transport=a['valid'] and abs(a['net'])<.03)
 out.update(checks=checks,passed=all(checks.values()))
 return out
cases=json.loads(Path('cases.json').read_text())
def run():
 controls=[read(f'reference{i}.txt',26) for i in (1,0)]
 large=json.loads(Path('large.json').read_text())
 raw={i:read(f'packet{i}.txt',30) for i in range(6) if Path(f'packet{i}.txt').exists()}
 ans=dict(audit=audit(),periodic=[[sample(d,j,pos(d)) for j in range(0,905,226)] for d in controls],experiments={i:analysis(d,i) for i,d in raw.items()})
 for i in (0,1):
  if i in raw:
   e=ans['experiments'][i]
   e['matched']=compare(raw[i],controls[i],113)
   e['larger']=compare(raw[i],large[i],113)
   e['larger_to_middle']=compare(raw[i],large[i],452)
 if 1 in raw:
  w=ans['experiments'][0]['samples'][-1]
  ans['calibrated']=all(max(ans['experiments'][i]['matched'].values())<.01 for i in (0,1)) and w['J']<.3 and w['signal']<.25
 if 2 in raw:
  assert all(x[1:]==y[1:] for x,y in zip(raw[1][:452],raw[2][:452]))
  ans['taper_loss']={name:(raw[1][452][i]-raw[2][452][i])/raw[1][0][24] for name,i in [('J',24),('core',25)]}
 if 3 in raw:
  a=[ans['experiments'][i] for i in (1,2,3)]
  vals=[x['samples'][-1]['core'] for x in a]
  ans['final_spread']=max(vals)-min(vals)
  ans['robust']=all(x['passed'] for x in a) and ans['final_spread']<.05 and ans['calibrated']
 if 5 in raw:
  ans['instrumentation_exact']=all(x[1:26]==y[1:26] for x,y in zip(raw[5],controls[1]))
 return ans
if __name__=='__main__':
 a=run();Path('results.json').write_text(json.dumps(a,indent=2)+'\n')
 for i,x in a['experiments'].items():
  print(i,x['checks'],x['quarter'][-1],x.get('matched'))
 print({k:v for k,v in a.items() if k not in ('audit','periodic','experiments')})
