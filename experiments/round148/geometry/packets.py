from spectra import *
import cmath,builtins
def packets(d,name,B,chi,ref,sigma=.18,mean=.6):
 # integer time, periodic w length 256. Axial modes with |p-mean| <=8 sigma.
 e=1/ref;dt=.2*e;T=40;period=256
 q=round(period/dt);assert abs(q*dt-period)<1e-9 and q%10==0
 k=K0*e**2;H=1+K0-k
 energy,free,n=weyl(B,chi)
 gap=energy([0]*d)[0]
 def dispersion(p):
  x=dt*p
  l=(3/d)*(k*(gap+4*sin(x/2)**2)+4*H*sin(2.5*x)**2)
  return phase(l)/(.8*e)
 def lap(x):
  return (dispersion(mean+x)-dispersion(mean-x))/(2*x)
 v=(4*lap(.00025)-lap(.0005))/3
 bins=[tau*i/period for i in range(-q//2,q//2) if abs(tau*i/period-mean)<8*sigma]
 weights=[exp(-.5*((p-mean)/sigma)**2).real for p in bins];mass=sum(weights);weights=[w/mass for w in weights]
 free=[exp(-1j*dispersion(p)*T) for p in bins]
 shift=[exp(-1j*p*dt*round(v*T/dt)) for p in bins]
 projection=sum(w*f*exp(1j*p*v*T) for p,f,w in zip(bins,free,weights))
 determin=sum(w*abs(y)**2 for w,y in zip(weights,shift))
 # Implement the loop on each of five payload counter values. Compare the resulting phase against an independent unencoded packet.
 correct=0;err=0
 for a,b in it.product(range(5),repeat=2):
  g=((1,)*d,0)
  for i,m in [(0,a),(1,b),(0,-a),(1,-b)]:g=group(B,g,(tuple(m*(i==j)%5 for j in range(d)),0))
  assert g[0]==(1,)*d
  coeff=sum(exp(1j*tau*chi*((z+g[1])%5)/5)*exp(-1j*tau*chi*z/5) for z in range(5))/5
  # Free temporal map commutes with counter translation, so evolve both arrays independently.
  data=[sqrt(w)*coeff*exp(-1j*dispersion(p)*T) for p,w in zip(bins,weights)]
  refwave=[sqrt(w)*f for w,f in zip(weights,free)]
  est=sum(y.conjugate()*x for x,y in zip(data,refwave))
  recovered=round(5*cmath.phase(est)/tau)*builtins.pow(chi,-1,5)%5
  correct+=int(recovered==a*b%5)
  err=max(err,abs(est-exp(1j*tau*chi*a*b/5)))
 return d,name,chi,ref,mean,sigma,v,abs(projection)**2,determin,correct,err
if __name__=='__main__':
 with open('packets.txt','w')as out:
  print('d type chi refinement p0 sigma v free_fidelity deterministic_fidelity recovered max_phase_error',file=out)
  for d in range(3,7):
   for name,B in forms(d):
    if any(B[-1]):continue
    for chi,ref in it.product((1,2),(1,8,64)):
     print(*packets(d,name,B,chi,ref),file=out)
  for d in [3,5]:
   name='pair'+str((d-1)//2)
   B=dict(forms(d))[name]
   for sigma in (.09,.045):print(*packets(d,name,B,1,64,sigma),file=out)
