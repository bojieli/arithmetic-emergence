import cmath,math,subprocess,tempfile,json
from pathlib import Path
from array import array
from concurrent.futures import ThreadPoolExecutor
tau=2*math.pi
def coeff(profile,L,k):
 w=cmath.exp(-1j*tau*k/L)
 z=sum(x*w**j for j,x in enumerate(profile[:L]))
 for s in range(len(profile)):
  if s%L==0:z=sum(x*w**j for j,x in enumerate(profile[s:s+L]))
  yield 2*z/L
  z=(z-profile[s]+profile[(s+L)%len(profile)])/w
def analytic(L,s):
 v=.25*.04**s
 def f(u):return .004*u*math.log(max(u*u,1.e-100))
 u=[sum(f(v*(math.cos(tau*(4*i/L+z)/5)+math.cos(tau*(3*i/L+2*z)/5))) for z in range(5))/5 for i in range(L)]
 return [abs(next(coeff(u,L,k))) for k in (1,2)]
def score(L,q,prec=None):
 buf=array('d',Path(f'{L}_{q}.bin').read_bytes())
 ix=0;rows=[]
 for a in range(-1,5):
  for b in range(-1,5):
   detected=[None]*(5*L);blank=0
   real=a>=0 and b>=0
   s=next(i for i in range(1,6) if 2*i%5==b) if real else 7
   expected=(q*a*b)%5 if real else None
   for t in range(7):
    y=buf[ix:ix+5*L];ix+=5*L
    if prec!=None:y=[round(v,prec) for v in y]
    for j,(z,r) in enumerate(zip(coeff(y,L,1),coeff(y,L,2))):
     if t<=s:blank=max(blank,max(abs(z),abs(r)))
     if detected[j] is not None or min(abs(z),abs(r))<=1e-11:continue
     phi=cmath.phase(z*z*r.conjugate())
     pred=3*round(phi*5/tau)%5
     err=abs(cmath.phase(cmath.exp(1j*(phi-tau*2*(expected or 0)/5))))
     detected[j]=(pred,t,err,abs(z),abs(r))
   hits=[d for d in detected if d is not None]
   g=.25*.04**s*.04/20
   rows.append(dict(a=a,b=b,blank=blank,right=sum((d is None and not real) or (real and d is not None and d[:2]==(expected,s+1)) for d in detected),n=5*L,first=detected[0],err=max((z[2] for z in hits),default=None),mag_error=max((abs(x/g-1) for z in hits for x in z[3:]),default=None)))
 assert ix==len(buf)
 return dict(L=L,q=q,precision=prec,miss=sum(z['n']-z['right'] for z in rows),maxerr=max((z['err'] or 0) for z in rows),maxmag=max((z['mag_error'] or 0) for z in rows),blank=max(z['blank'] for z in rows),rows=rows)
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as d:
  exe=d+'/meet'
  subprocess.run(['c++','-std=c++17','-O3','meet.cpp','-o',exe],check=True)
  def calc(t):
   L,q=t
   data=subprocess.check_output([exe,str(L),str(q)])
   Path(f'{L}_{q}.bin').write_bytes(data)
   r=score(L,q)
   print(L,q,r['miss'],r['maxerr'],r['maxmag'],r['blank'],flush=True)
   return r
  with ThreadPoolExecutor(4) as pool:out=list(pool.map(calc,[(L,q) for L in (12,24,36,60) for q in (1,-1,0)]))
 Path('results.json').write_text(json.dumps(out,indent=1))
