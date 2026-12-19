from blocks import *
# Bloch sum over all r=1 modes independent of the transform ordering in run.cpp
u=[complex(*map(float,l.split()[1:]))for l in sys.stdin]
N=len(u);assert N==1000
out=[0j]*N;L=10
for i,j,w in product(range(L//5),range(L),range(L)):
 p=tuple(tau*h/L for h in (i,j,w))
 vals,V=xy(1,*map(corrected,p[:2]))
 r=[0j]*5
 for b,v in zip(vals,V):
  a=common(p)+core.K*(b+2-2*corrected(p[2]).real)
  phi=exp(-1j*core.shape(law(a))[1])*v[0].conjugate()*5/N
  for k in range(5):r[k]+=v[k]*phi
 for index in range(N):
  x=index//(5*L*L)*5+index%5;y=(index//(L*5))%L;z=index//5%L
  out[index]+=r[x%5]*exp(1j*(p[0]*x+p[1]*y+p[2]*z))
err=sqrt(sum(abs(a-b)**2 for a,b in zip(u,out)))
print('impulse_L2',err)
assert err<1e-10
