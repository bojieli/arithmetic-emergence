from response import *
from itertools import accumulate
import subprocess,tempfile
Ns=(40,80,160,320)
powers=(.025,.05,.1)
endpoints=(64,256,1024,4096)
def verify():
 for line in Path('protocol.sha256').read_text().splitlines():
  h,p=line.split()
  assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
def series(q,k):
 l=lam(q);m=C-lam(q+k)
 z=cmath.exp(1j*angle(l));d=-z
 a,b=solve(lam(k)-fp(A),lam(k)-fp(B),lam(k),lam(k))
 x,y=1,previous(l);u,v=0,0
 for g,t in zip([a,b,b,a],U):
  u,v=(2+.04*(fp(t)-m))*u-v+.04*.2*g*x/t,u
  x,y=(2+.04*(fp(t)-l))*x-y,x
 assert abs(x-z)<1e-12
 e,f0=matrix(m,[1.,0]);g,w=matrix(m,[0,1.])
 det=(d-e)*(d-w)-g*f0
 assert abs(det)>1e-10
 s=((d-w)*u+g*v)/det
 r=(f0*u+(d-e)*v)/det
 theta=angle(m)
 p=((e-cos(theta))*s+g*r)/sin(theta)
 bound=2*abs(s)+abs(p)
 ans={}
 for t in endpoints:
  n=t//4
  # Four-step driven response, zero initial data for the source derivative.
  response=(d**n-cos(theta*n))*s-sin(theta*n)*p
  ans[t]=(response/z**n).imag
 return dict(side=m,detuning=min(abs(d-cmath.exp(sign*1j*theta)) for sign in [-1,1]),bound=bound,phase=ans)
def analyze(z,vac):
 x=[t/q for t,q in zip(z,vac)]
 dx=[cmath.phase(t*s.conjugate()) for t,s in zip(x[1:],x)]
 ang=list(accumulate(dx,initial=0.))
 return dict(min_ratio=min(map(abs,x)),peak=max(map(abs,ang)),step=max(map(abs,dx)),end=[ang[j] for j in endpoints])
def output(samples,j):
 return [complex(*row[j:j+2]) for row in samples]
def scan(n,binary):
 k=tau/n
 bkg=prepare(n);fields={};info=[]
 for phi in [0.]+[s*a for a in powers for s in [1,-1]]:
  i,F=bkg(phi);fields[phi]=F;info.append(i)
 records=[];checks=[]
 for mode,q in enumerate([pi/10,pi/5]):
  a=previous(lam(q))
  side=[series(q,sign*k) for sign in (1,-1)]
  direct=[sum(z['phase'][t] for z in side)/2 for t in endpoints]
  bound=sum(z['bound'] for z in side)/2
  traces={}
  for phi,F in fields.items():
   raw=f'{n} {mode} {phi} {q} {a.real} {a.imag}\n'+''.join(f'{g} {t}\n' for row in F for g,t in row)
   out=subprocess.check_output([binary],input=raw,text=True)
   rows=[list(map(float,line.split())) for line in out.splitlines()]
   assert len(rows)==4097 and all(len(r)==8 and all(map(isfinite,r)) for r in rows)
   if n==80 and abs(phi)==.1 and mode==0:
    checks.append(dict(phi=phi,previous=[a.real,a.imag],q=q,background=F,trace=rows))
   traces[phi]=[output(rows,j) for j in range(0,8,2)]
  v=traces[0][0]
  assert max(abs(v[t]-cmath.exp(1j*angle(lam(q))*t/4)) for t in range(0,len(v),4))<1e-9
  for phi in powers:
   a1,a2,c1,c2=traces[phi];b1,b2,d1,d2=traces[-phi]
   diff=max(abs(t-u) for x,y in [(a1,b1),(a2,[-t for t in b2]),(a1,d1),(a2,d2),(c1,b1),(c2,b2)] for t,u in zip(x,y))
   plus=analyze([x+y for x,y in zip(a1,a2)],v);minus=analyze([x+y for x,y in zip(b1,b2)],v)
   smooth=analyze(a1,v)
   odd=[(x-y)*.5 for x,y in zip(plus['end'],minus['end'])]
   even=[(x+y)*.5 for x,y in zip(plus['end'],minus['end'])]
   records.append(dict(n=n,mode=mode,phi=phi,frequency=angle(lam(q))/.8,side=side,analytic=direct,bound=bound,plus=plus,minus=minus,smooth=smooth,
    symmetry=diff,odd=odd,even=even,odd_per_phi=[r/phi for r in odd],
    odd_rate=[r/(phi*t*.2) for r,t in zip(odd,endpoints)],even_rate=[r/(phi*phi*t*.2) for r,t in zip(even,endpoints)]))
 return dict(n=n,background=info,records=records),checks
def main():
 verify()
 data=[]
 with tempfile.TemporaryDirectory() as base:
  exe=str(Path(base)/'probe')
  subprocess.run(['c++','-O3','-std=c++17','probe.cpp','-o',exe],check=True)
  for n in Ns:
   entry,c=scan(n,exe);data.append(entry)
   if c:Path('gpu_input.json').write_text(json.dumps(c,separators=(',',':'),allow_nan=False)+'\n')
 Path('results.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
 y=[r for p in data for r in p['records']]
 print('min detuning, max derivative bound',min(q['detuning'] for r in y for q in r['side']),max(r['bound'] for r in y))
 print('max symmetry',max(r['symmetry'] for r in y))
 print('min ratio, largest step, peak',min(r[k]['min_ratio'] for r in y for k in ['plus','minus','smooth']),max(r[k]['step'] for r in y for k in ['plus','minus','smooth']),max(r[k]['peak'] for r in y for k in ['plus','minus','smooth']))
 for a in powers:
  b=[r for r in y if r['phi']==a]
  print(a,'end derivative error',max(abs(x-z) for r in b for x,z in zip(r['analytic'],r['odd_per_phi'])))
  for k in ['odd_rate','even_rate','odd','even']:
   print(k,[max(abs(r[k][j]) for r in b) for j in range(4)])
if __name__=='__main__':main()
