from scan import *
from math import ceil
import tempfile,subprocess
def job(z,frac):
 e=D(str(z['e']));P=D(str(z['phi']));x=z['peak'];w=z['dq']
 for n in range(100,10000010,10):
  k=round(n*(z['q']+frac*w)/(2*pi))
  q=k*2*pi/n
  if abs(q-z['q']-frac*w)<.02*w:break
 else:raise ValueError
 l=e*e*D('.21591825714206947')+4*K*e*e*D(str(sin(q/2)))**2+4*(1+K-K*e*e)*D(str(sin(2.5*q)))**2
 u,d,_=transfer(l,e,P,'new')
 rate=abs(cmath.acos((float(u)+1j*sqrt(float(-d)))/2).imag)/(.8*float(e)) if d<0 else 0
 assert (frac==0)==(rate>0)
 coeff,_=orbit(e*P)
 data=[]
 for sign in [1,-1]:
  for i,(m,s,v) in enumerate(coeff):
   U=((m+s+D('.8'))*5).exp()
   if i>=2:U=-U
   data.extend([sign*(U-v),v])
 blocks=ceil(20/z['rate']/(4096*.2*float(e)))
 return [blocks,l,C,gamma,e,0,*data],dict(e=float(e),P=float(P),N=n,k=k,frac=frac,pred=rate,blocks=blocks)
cases=[job(z,t) for z in json.load(open('resonance.json')) if z['law']=='new' and z['e'] in [1/32,1/128,1/512] and (z['phi']==.1 or z['e']==1/32 and z['phi']==-.01) for t in [0,2]]
with tempfile.TemporaryDirectory() as tmp:
 exe=tmp+'/wave'
 subprocess.run(['c++','-O3','-std=c++17','evolve.cpp','-o',exe],check=True)
 raw=subprocess.check_output([exe],input=''.join(' '.join(map(str,c))+'\n' for c,_ in cases),text=True)
rows=[]
for (_,z),row in zip(cases,raw.splitlines()):
 y=list(map(float,row.split()))
 assert len(y)==z['blocks']
 a=y[len(y)//4:]
 m=(len(a)-1)/2
 rate=sum((i-m)*x for i,x in enumerate(a))/sum((i-m)**2 for i,x in enumerate(a))/(.2*4096*z['e'])
 z.update(observed=rate,peak=max(y),y=y)
 print(z['e'],z['P'],z['N'],z['k'],z['pred'],rate,max(y))
 rows.append(z)
Path('verification.json').write_text(json.dumps(rows,indent=1))
