from config import *
def response(key,ic):
 n,d=pairs[key]
 a=.2/d;K=K0/d**2;H=1+K0-K
 weights=[]
 for m in range(45*d):
  r=m/(15*d)
  shape=exp(-r*r/2)*(.5+.5*cos(2*pi*(r-2.5)) if r>2.5 else 1.)
  weights.append(shape*cos(.5*ic*m*a)*(2 if m else 1))
 T=280*d+1
 u=[0.]*T;y=[0.]*T
 for j in range(n//2+1):
  k=2*pi*j/n
  U=fsum(w*cos(m*k) for m,w in enumerate(weights))*(1 if j==0 or j==n//2 else 2)*cos(k*200*d)/n
  L=2*(K*(1-cos(k))+H*(1-cos(5*k)))
  F=.08*gamma*L*(1-L/C)**2
  h=[2.+.04*(fp(t)-L) for t in range(4)]
  V=U;Y=Z=0.
  for t in range(T):
   u[t]+=U
   y[t]+=Y
   Y,Z=h[t%4]*Y-Z+F*soft[t%4]*U,Y
   U,V=h[t%4]*U-V,U
 return [[x/soft[t%4] for t,x in enumerate(r)] for r in (u,y)]
if __name__=='__main__':
 for key in pairs:
  for ic in (1,2):
   Path(f'{key}-{ic}-spec.json').write_text(json.dumps(response(key,ic)))
