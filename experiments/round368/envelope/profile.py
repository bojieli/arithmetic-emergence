from pathlib import Path
exec(Path('solve.py').read_text().split('cases=')[0].replace('return P-T,np.sqrt((u*u)@(r*r)),(2*T-P)/T,res','return r,u,v,P-T,np.sqrt((u*u)@(r*r))'))
from scipy.fft import dst
m=np.sqrt(np.linalg.eigvalsh((np.diag(4-2*np.cos(2*np.pi*np.arange(5)/5))-np.roll(np.eye(5),1,axis=1)-np.roll(np.eye(5),-1,axis=1))/8)[0])
if __name__=='__main__':
 for dx,L in [(.04,80),(.02,80),(.02,160)]:
  r,u,v,B,S=solve(1,1,dx,L)
  print('mesh,box,B,S,m',dx,L,B,S,m)
  # integrate the sine transform at exact cutoffs using spectral quadrature
  from scipy.integrate import quad
  for R in [16,20,40,80,160]:
   ell=R/S;k=.069*ell
   tail=1-quad(lambda p:2*dx/np.pi*(np.sin(r*p)@u)**2,0,k,epsabs=1e-13,epsrel=1.e-13)[0]
   print(R,'tB',2*m*ell*ell/B,'action',4*np.pi/(m**3*ell),'outside',tail,'central -s',v[0]/(m*ell)**2)
