from response import *
def resonant(N):
 k=tau/N
 def detune(q):return angle(lam(q))+angle(C-lam(q+k))-pi
 lo=0;hi=.05
 assert detune(lo)<0<detune(hi)
 for _ in range(72):
  z=(lo+hi)/2
  if detune(z)>0:hi=z
  else:lo=z
 q=(lo+hi)/2
 a=lam(q);b=C-lam(q+k)
 mu=cmath.exp(1j*angle(a))
 g0,g1=solve(lam(k)-fp(A),lam(k)-fp(B),lam(k),lam(k))
 # Plane-wave Fourier coefficients split equally over k and -k.
 def coupling(source,target,first_positive):
  x=1;y=previous(source)
  if not first_positive:y=y.conjugate()
  p,r=0,0
  for g,t in zip([g0,g1,g1,g0],U):
   p,r=(2+.04*(fp(t)-target))*p-r+.04*.1*g*x/t,p
   x,y=(2+.04*(fp(t)-source))*x-y,x
  d=previous(target)
  if first_positive:d=d.conjugate()
  c=(r-d.conjugate()*p)/(d-d.conjugate())
  return -c if first_positive else c
 ab=coupling(a,b,True);ba=coupling(b,a,False)
 split=cmath.sqrt(ab*ba)/mu
 if split.real<0:split=-split
 ratio=ab/(mu*split)
 # Complementary sector modulo parity visited under repeated scattering.
 rest=[]
 for j in range(N):
  e=lam(q+j*k)
  if j%2:e=C-e
  for sign in [1,-1]:
   if (j,sign) in [(0,1),(1,-1)]:continue
   rest.append(abs((-1)**j*cmath.exp(sign*1j*angle(e))-mu))
 return dict(initial=[ratio.real,ratio.imag],N=N,q=q,q_over_k=q/k,detuning=detune(q),coupled_gap=min(rest),ordinary=a,complementary=b,
             first_coupling=abs(ab),second_coupling=abs(ba),real_splitting=abs(split.real),imag_splitting=abs(split.imag))
if __name__=='__main__':
 z=[resonant(N) for N in [40,80,160,320]]
 print(*z,sep='\n')
 Path('resonance.json').write_text(json.dumps(z,indent=2)+'\n')
