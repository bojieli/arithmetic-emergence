from overlap import mismatch
from score import *
from scipy.integrate import quad
def verify():
 rows=[];table=[]
 for r in [.8,.95,1.25]:
  x,T,rho=paths(r)
  for i in range(0,len(t),128):
   u=t[i]-x[i,0]/c
   U=quad(lambda z:null(z,r)[1]**2,0,u,points=[96/c,160/c],epsabs=1e-12,epsrel=1e-13)[0]
   assert abs(U-T[i,0])<2e-10
  assert max(abs(x[:,0]/c+t-T[:,0]))<1e-11
  print('u endpoint, T endpoint, velocity, X=0 transition end',r,u,T[-1,0],(x[-1,0]-x[-2,0])*4/c,.5*(160/c+null(160/c,r)[0]))
  for k in [1,2]:
   z,grid,e=analytic(r,12,k)
   err=max(abs(z[:,0]-line(T[:,0],np.zeros_like(t),k,12)))
   assert err<1e-10,(r,k,err)
   a,b,_=coords(256,np.arange(-640,640),r)
   assert max(abs(grid-line(a,b,k,12,5120)))<1e-10
   f=ph(z[:,0]);p=2*k-2
   def series(j,d=4,m=1):
    q=np.load(name((j,r,m,d,12,0)))['hist']
    return q[:,0,p]+1j*q[:,0,p+1]
   u0,u1,u2=[series(j) for j in [2,3,4]]
   d0=max(abs(u0-z[:,0]));d1=max(abs(u1-z[:,0]));d2=max(abs(u2-z[:,0]))
   step=max(abs(series(3,8)-u1))
   shift=max(abs(series(4,4,0)-u2))
   rows.append(dict(r=r,K=k,err25=d0,err125=d1,err0625=d2,order1=np.log2(d0/d1),order2=np.log2(d1/d2),step=step,backgrounds=shift,quad=err))
   assert max(abs(long_rest(3,k)[:1025]-ph(np.load(name((3,1,1,4,12,0)))['hist'][:,0,p]+1j*np.load(name((3,1,1,4,12,0)))['hist'][:,0,p+1])))<1.e-8
  for W in [12,36]:
   grid=np.arange(-320.,-96.,.0625)
   norm=mismatch(r,W)
   print('initial mismatch X and velocity',r,W,norm)
 save('verify',rows)
def compare():
 prior=Path('../../round1219/wave/data')
 table=[]
 for r in [.8,.95,1.25]:
  x,T,rho=paths(r);tau=T[:,0]
  def rates2(err,i):
   w=np.arange(4*i,len(t));p,q=np.where(tau[w][None,:]-tau[w][:,None]>=32-1e-10)
   p=w[p];q=w[q]
   peak=lambda z:z[np.argmax(abs(z))]
   u,v=[1e6*(a[q]-a[p])/(tau[q]-tau[p]) for a in err]
   return dict(light=peak(u),heavy=peak(v),gap=peak(v-u),n=len(p))
  for j in [2,3,4]:
   h=2.**-j
   for a in ([1,.0625,0] if j<4 else [0]):
    if a:
     ref,obs=[np.load(prior/f'{h}_4_{a}_{s}.npz')['q'] for s in [1,r]]
     assert max(abs(obs[:,6]-x[:,0]))<1e-8
    else:obs=np.load(name((j,r,1,4,12,0)))['hist'][:,0]
    err=[]
    for o,K in [(7,1),(11,2)]:
     if a:p=ph(ref[:,o]+1j*ref[:,o+1]);y=ph(obs[:,o]+1j*obs[:,o+1])
     else:
      p=long_rest(j,K);k=2*K-2;y=ph(obs[:,k]+1j*obs[:,k+1])
     err.append(PchipInterpolator(p,np.arange(1409)/4)(y)-tau)
    for start in [0,184]:
     table.append(dict(h=h,A=a,r=r,start=start,**rates2(err,start)))
 save('comparison',table)
if __name__=='__main__':verify();compare()
