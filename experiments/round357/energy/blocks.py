import sys
sys.path.insert(0,'../../round344/full')
from graph import *
L=20;r=int(sys.argv[1])
out=array('d')
for k in range(L//5):
 x=tau*k/L
 for j in range(L):
  y=tau*j/L
  H,V=xy(r,corrected(x),corrected(y))
  for a in range(L):
   w=tau*a/L
   for i in R:
    Y=common((x,y,w))+core.K*(H[i]+2-2*corrected(w).real)
    assert Y>=-1e-12
    out.append(core.shape(max(0.,law(Y)))[1])
    for b in R:
     z=V[i][b]*exp(1j*x*b)
     out.extend((z.real,z.imag))
with open(sys.argv[2],'wb') as f:out.tofile(f)
