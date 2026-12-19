from acquire import cases
from array import array
from math import pi,cos,sin,atan2,log,remainder
import cmath,json
from pathlib import Path
K=.20890894205034952;C=12*(1+K);U=84.79318771573914
h=.04;V=U+h*(-C*U+U*(.2*log(U)-1))
delta=2*pi/5
def pred(L,q,e,g,a,b):
 d=[10,6,2,-2,-6][b]
 steps={1:K,-1:K,5:1,-5:1}
 r=[(k,steps[d-j])for j,k in steps.items() if d-j in steps]
 H=20*h**4*e**3*sum(i*i*j for i,j in r)/(40*V*V)
 lam=4*(K*sin(pi/L)**2+sin(5*pi/L)**2)
 G=20*g*h**3*e**4*(1-lam/C)*sum(i*j for i,j in r)/(120*U*U)
 x=cmath.exp(1j*delta*(q*a*b%5))
 return -H*x**(-2),-H*x**4,G*x
def analyze(i,case):
 L,q,e,g=case
 d=array('d',Path(str(i)+'.bin').read_bytes())
 assert len(d)==36*4*L
 rows=[]
 for n in range(36):
  a,b=n//6-1,n%6-1
  def profile(t):return d[(4*n+t)*L:(4*n+t+1)*L]
  def coefficients(t):
   return [2/L*sum(v*cmath.exp(-2j*pi*k*w/L)for w,v in enumerate(profile(t)))for k in [1,2]]
  active=a>=0 and b>=0
  z=[coefficients(t) for t in range(4)]
  first=next((j for j in range(3) if min(map(abs,z[j]))>1e-10),None)
  maxearly=max(abs(x)for entry in z[:2]for x in entry)
  x,y=z[2]
  u,v=z[3]
  theta=cmath.phase(-x*x*y.conjugate())
  p=q*a*b%5
  pr=(round(theta/delta)*3)%5 if first==2 else None
  r=dict(a=a,b=b,active=active,first=first,guess=pr,truth=p if active else None,early=maxearly,peak=min(abs(x),abs(y)),both=max(abs(x),abs(y)))
  # Recompute the orientation-sensitive sum for each of L distinct cyclic origins.
  count=[0]*7
  for offset in range(L):
   p0=profile(2)
   segment=p0[offset:]+p0[:offset]
   x1,y1=[2/L*sum(v*cmath.exp(-2j*pi*k*w/L)for w,v in enumerate(segment))for k in [1,2]]
   if first!=None and first<2:guess=6
   elif min(abs(x1),abs(y1))<=1e-10:guess=5
   else:guess=round(cmath.phase(-x1*x1*y1.conjugate())/delta)*3%5
   count[guess]+=5
  r['counts']=count
  if active:
   X,Y,G=pred(L,q,e,g,a,b)
   forecast=cmath.phase(-(X+G)**2*Y.conjugate())
   r.update(angle=theta,phase_error=abs(remainder(theta-2*p*delta,2*pi)),phase_miss=abs(remainder(theta-forecast,2*pi)),
      G=[G.real,G.imag],H=abs(X),ratio=abs(G/X),explicit1=[u.real,u.imag],explicit2=[v.real,v.imag],
      explicit1_error=abs(u/G-1) if g else None,explicit2_size=abs(v/X),original_error=abs((x-u)/X-1),
      x_error=abs((x-X-G)/X),y_error=abs(y/Y-1))
  rows.append(r)
 act=[r for r in rows if r['active']];blank=[r for r in rows if not r['active']]
 stats=dict(correct=sum(r['truth']==r['guess']for r in act),blank=sum(r['first']==None for r in blank),silent=sum(r['first']==None for r in act),
   early=max(r['early']for r in rows),min_signal=min(r['peak']for r in act),max_solo=max(r['both']for r in blank),
   origin_pass=sum(r['counts'][r['truth']] for r in act),origin_blank=sum(r['counts'][5] for r in blank),
   early_triggers=sum(r['first'] in [0,1]for r in rows))
 for key in ['phase_error','phase_miss','ratio','explicit1_error','explicit2_size','original_error','x_error','y_error']:
  stats[key]=max(r[key] or 0 for r in act)
 return dict(case=case,results=rows,summary=stats)
if __name__=='__main__':
 allrows=[]
 for i,c in enumerate(cases()):
  j=analyze(i,c);allrows.append(j)
  print(i,*c,*['%.4g'%v for v in j['summary'].values()])
 Path('results.json').write_text(json.dumps(allrows,indent=1))
