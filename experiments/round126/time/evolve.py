from spectra import *
from tempfile import TemporaryDirectory
from concurrent.futures import ThreadPoolExecutor
import subprocess
def trials(d):
 for law in ['normalized','root','fixed']:
  for A in ([.01]if law=='fixed'else [.01,.03,.1,-.01]+([0]if law=='normalized'else [])):
   m=A/d if law=='normalized' else A/math.sqrt(d)if law=='root' else A
   for delta in (1e-4,1e-5):
    for charged in (0,1):
     for beta in (0,1):yield d,law,A,m,delta,charged,beta
@cache
def ref(d,m,charged,beta):
 phi=D(str(m))*d;lam=K*band(-1)[0]/(d*d)
 ga=D('.001')
 om=omega(d,lam,2 if charged else -1,phi,beta,ga,power=5)
 theta=om*4*h/d;u=p=D(1)
 for a in [g0,g1,g1,g0]:
  y=phi*a;B=y/(1+y*y).sqrt()
  stiff=lam-2*lam*ga*B if charged else lam+(1-lam/C)**2*(-2*lam*ga*B+5*beta*(y/d)**4)
  x=1+(eta if a==g0 else 1/eta)-h*h*stiff
  p,u=u,x*u-p
 z=float((u-1+2*sine(theta/2)**2)/sine(theta))
 return float(om),[math.cos(.8*j*float(om))+z*math.sin(.8*j*float(om))for j in range(251)]
def batch(d):
 jobs=list(trials(d))
 inp=''.join(f'{d} {charged} {beta} {m} {delta*sign}\n'for d,law,A,m,delta,charged,beta in jobs for sign in (1,-1))
 raw=subprocess.check_output([exe],text=True,input=inp)
 lines=iter(raw.splitlines())
 out=[]
 for d,law,A,m,delta,charged,beta in jobs:
  pos,neg=([float(v)for v in next(lines).split()]for i in range(2))
  peak=max(pos[0],neg[0]);y=[(u-v)/2 for u,v in zip(pos[1:],neg[1:])]
  value=math.fsum(x*(l+r)for l,x,r in zip(y,y[1:],y[2:]))/(2*math.fsum(x*x for x in y[1:-1]))
  freq=math.acos(value)/.8;expect,signal=ref(d,m,charged,beta)
  mismatch=max(abs(x-delta/d*w)for x,w in zip(y,signal))
  out.append(dict(d=d,law=law,A=A,m=m,delta=delta,charged=charged,beta=beta,peak=peak,omega=freq,expected=expect,error=abs(expect-freq),mismatch=mismatch,trace=y))
 assert next(lines,None)==None
 print(d,max(x['error']for x in out),flush=True)
 return out
if __name__=='__main__':
 with TemporaryDirectory()as tmp:
  exe=tmp+'/verify'
  subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off','evolve.cpp','-o',exe],check=True)
  with ThreadPoolExecutor(4)as pool:
   rows=sum(pool.map(batch,[2**j for j in range(9)]),[])
 Path('trajectory.json').write_text(json.dumps(rows,allow_nan=False,separators=(',',':')))
