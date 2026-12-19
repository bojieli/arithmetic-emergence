import numpy as np
rng=np.random.default_rng(13)
B,x,y,c,d,r=rng.normal(size=(6,10000))
q=x+1j*y;z=c+1j*d;Q=q.conj();S=z.conj()
L=2*B*q+2*Q*z+S*S;M=r*(2*B*z+q*q+2*Q*S)
g=.5*(B*L+Q*M+z*L.conj()+S*M.conj())
j=.5*(B*M+q*L+Q*M.conj()+S*L.conj())
formula=-5*(r+.5)*B*(q*z*z).imag-2.5*r*(q**3*z).imag-2.5*(Q*z**3).imag
np.testing.assert_allclose(formula,(Q*g+2*S*j).imag,atol=5e-13)
print('random torque identity max abs',max(abs(formula-(Q*g+2*S*j).imag)))
for u in (0,1):
 for b in (0,.01,.1,.5,1):
  a=[];errs=[]
  for k in range(9):
   f=f'{u}_{b}_{2**k}_0.05'
   t,v,w,z=np.fromfile('stabledata/'+f).reshape(-1,4).T
   orig=np.fromfile('data/'+f).reshape(-1,4)
   assert len(t)==2001
   errs.append(max(abs(v-z)))
   assert max(abs(orig[:,3]-z))<1e-12
   a.append(max(abs(z)))
  print(u,b,'start,final,ratio,max balance error',a[0],a[-1],a[-2]/a[-1],max(errs))
