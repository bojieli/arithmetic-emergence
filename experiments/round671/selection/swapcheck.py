from source import *
M=np.load('../../round609/commuting/Cswap.npy')
x,y,z=np.indices((5,5,5)).reshape(3,125)
def plane(i,j,k):
 return np.exp(2j*np.pi*(x*i+y*j+2*z*k)/5)
def check_swap():
 a=plane(0,0,1)
 print('swap')
 for i in range(5):
  u=plane(i,0,2);b=np.sqrt(np.vdot(u,M@u).real/125)
  assert np.max(abs(M@u-b*b*u))<1e-12
  print(i,b,abs(np.vdot(a*a,u))/125)
 print('uniform zero mode residual',max(abs(M@plane(0,0,0))))
def native():
 print('native')
 for w,R in [(.407,500),(.414,500),(.4154,1200)]:
  a=np.load(f'../../round666/window/core_{w}_1_{R}.npz')
  x=mix.unpack(a['A'])[1][0,lookup]
  ev,V=np.linalg.eigh(mat(2))
  y=x*x
  print(w,'normalized band components',np.sqrt(ev[::5]),np.linalg.norm((V.conj().T@y).reshape(5,5),axis=1)/np.linalg.norm(y))
check_swap();native()
