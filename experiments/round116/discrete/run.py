from acquire import cases,Path
from array import array
from math import pi,remainder
import cmath,json
def analyze(i,case):
 n,q,e,g=case
 raw=array('d',Path(f'{i}.bin').read_bytes());assert len(raw)==36*4*n
 data=[]
 scale=2*pi/5
 weights=[[2/n*cmath.exp(-2j*pi*k*j/n)for j in range(n)]for k in (1,2)]
 def harm(profile):return [sum(v*z for v,z in zip(profile,w))for w in weights]
 def read(z):
  if min(map(abs,z))<=1e-10:return None
  return 3*round(cmath.phase(-z[0]**2*z[1].conjugate())/scale)%5
 for r in range(36):
  a,b=r//6-1,r%6-1
  target=q*a*b%5 if min(a,b)>=0 else None
  p=[raw[(4*r+j)*n:(4*r+j+1)*n]for j in range(4)]
  z=[harm(row)for row in p]
  first=next((j for j in range(3)if read(z[j])!=None),None)
  guess=None if first==None else read(z[first])
  origins=sum(5 for j in range(n) if read(harm(p[2][j:]+p[2][:j]))==target and first in (None,2))
  angle=cmath.phase(-z[2][0]**2*z[2][1].conjugate())
  carried=round(cmath.phase(z[3][0])/scale)%5 if abs(z[3][0])>1e-10 else None
  data.append(dict(a=a,b=b,target=target,first=first,guess=guess,origins=origins,early=max(abs(x)for h in z[:2]for x in h),signal=min(map(abs,z[2])),peak=max(map(abs,z[2])),phase_error=abs(remainder(angle-2*scale*target,2*pi)) if target!=None else None,source=carried,sourceDC=sum(p[3])/n,coeff=z))
 act,off=([v for v in data if (v['target']==None)==blank]for blank in [False,True])
 summary=dict(case=case,hit=sum(r['guess']==r['target'] and r['first']==2 for r in act),silent=sum(r['first']==None for r in act),blank=sum(r['first']==None for r in off),early=max(r['early']for r in data),floor=min(r['signal']for r in act),leak=max(r['peak']for r in off),err=max(r['phase_error']for r in act),origins=sum(r['origins']for r in act),missing_origins=sum(r['origins']for r in off),known_source=sum(r['source']==r['target']for r in act),min_source=min(abs(r['coeff'][3][0])for r in act),minDC=min(r['sourceDC']for r in act))
 return dict(summary=summary,data=data)
out=[analyze(i,c)for i,c in enumerate(cases())]
for entry in out:print(*entry['summary'].values())
Path('results.json').write_text(json.dumps(out,default=lambda x:[x.real,x.imag],allow_nan=False,indent=1))
