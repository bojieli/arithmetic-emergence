from stationary import *
from weakchange import W,c
from scipy.interpolate import CubicSpline
from concurrent.futures import ProcessPoolExecutor
def run(pure):
 rr=Path('../../round494/moving')/('rawm0.394591845_0.5_500.0_4_'+str(pure)+'.npz')
 initial=np.load(rr)
 r=np.arange(.25,500,.5)
 if pure:
  import hill
  h,x=hill.load(.412,.5,400,4,False)
  x={j:CubicSpline(np.r_[-h[0],h],np.concatenate([a[:1],a]))(np.minimum(r,h[-1]))[:,sub//5] for j,a in x.items()}
  x[0]=1+(x[0]-1)*np.minimum(1,h[-1]/r)[:,None]
  X=np.stack([x[0]]+[p for j in range(1,5) for p in (x[j].real,x[j].imag)],axis=1).real
 else:X=np.load('../../round486/mixed/rawm0.412_0.5_500.0_4_0.npz')['A'].copy()
 w0=.412
 for w in [.412,.414,.415,.4153]:
  replace(0)
  if w>w0:
   scale=(W.mu-w*w)/(W.mu-w0*w0)
   X[:,0]-=1
   XX=CubicSpline(np.r_[-r[:2][::-1],r],np.concatenate([X[:2][::-1],X]))(np.sqrt(scale)*r)
   X=XX*scale**np.array([1,1,1,2,2,3,3,4,4])[None,:,None]
   X[:,0]+=1
  X=mix.solve(X,r,w,.5,4)
  assert X is not None
  a=unpack(X)[1][:,lookup]@W.U.conj()/12.5
  u=np.linalg.norm(a,axis=1)
  fac=np.sum(r*r*u**4)/np.sum(r*r*u**2)
  F=np.array([0,1,1,4,4,9,9,16,16])[None,:,None]
  Q=w*np.sum(weights*F*X**2*r[:,None,None]**2)
  pred=0 if pure else 5*(.07394459-.09933902)*fac/W.mu*1e6
  replace(1);Y,t,it=solve(X,r,w,1,Q)
  y=1e6*(t/w-1)
  print('result',pure,w,W.m-w,fac,Q,pred,y,y/(W.m-w)**(2+pure),flush=True)
  w0=w
if __name__=='__main__':
 with ProcessPoolExecutor(2) as pool:list(pool.map(run,[0,1]))
