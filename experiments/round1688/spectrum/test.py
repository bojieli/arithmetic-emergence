import numpy as np
a,b=np.array([480.413,416.719])/1200
c,d=.4156269377774534,.3594356706798569
def spectrum(n):
 u=np.linspace(-1,1,n+1)
 F=(1-u*u)**6
 G=.47915742374995507*(1-15*u*u)*F
 for f in (a,b,a-b,a+b,c,d,c-d):
  for W in (72,144):
   phase=np.cos(f*W*u)
   x,y=[phase@p*2/n for p in (F,G)]
   yield f,W,x,y,abs(y/x)
s=np.array(list(spectrum(32768)))
assert np.allclose(s,np.array(list(spectrum(65536))),rtol=1e-5,atol=1e-13)
for r in s:print(' '.join('%.7g'%v for v in r))
