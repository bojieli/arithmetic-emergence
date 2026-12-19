from score import *
def mismatch(r,W):
 grid=np.arange(-320.,-96.,.0625)
 data=initial(grid,r,W,False)
 raw=initial(grid,r,W,True)
 T,X,rho=coords(0,grid,r)
 L=2560
 n=int(10*L/(2*np.pi*W))+1
 k=np.arange(-n,n+1)*2*np.pi/L;w=W*np.sqrt(2*np.pi)/L*np.exp(-.5*(W*k)**2)
 result=[]
 for K in [1,2]:
  m=mass(K);om=np.hypot(m,c*k);f=(1+m/om)/2
  X1=np.exp(1j*(X[:,None]*k-T[:,None]*om))*(w*f)
  X2=np.exp(1j*(X[:,None]*k+T[:,None]*om))*(w*(1-f))
  Q=np.sum(X1+X2,axis=-1)
  P=1j*((X2-X1)@om*(1+rho*rho)+c*(1-rho*rho)*((X1+X2)@k))/2
  result.append((Q.real,Q.imag,P.real,P.imag))
 out=np.array(result).transpose(1,0,2)[[0,1,2,3]].reshape(2,2,2,-1).transpose(0,2,1,3).reshape(8,-1)
 if W==36:assert abs(raw-out).max()<1e-12
 return abs(data-out).max(),abs(data[:,grid>=-120]-out[:,grid>=-120]).max()
