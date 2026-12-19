from harmonic import *
def decompose(ref,var,p,l=540,h=8640,K=2):
 o,period,*other=spectral(ref,var,p,l,h)[0]
 b=2*np.pi/period
 I=slice(l,h+1)
 u=t[I]-(l+h)/2
 v=u/np.max(abs(u))
 A=np.exp(1j*u[:,None]*(o+b*np.arange(-K,K+1)))
 H=np.sqrt(np.hanning(len(u)))[:,None]
 X=np.concatenate([A,A*v[:,None],A*(v*v)[:,None]],axis=1)
 W=np.linalg.pinv(X*H)*H.T
 base=(W@ref[0][I]).reshape(3,-1);imp=(W@var[0][I]).reshape(3,-1)
 # derivative of the fitted response divided by the baseline at each frequency
 rel=imp[0]/base[0]
 trend=(imp[1]/base[0]-base[1]/base[0]*rel)/np.max(abs(u))
 return 1e6*trend.imag/o,rel
if __name__=='__main__':
 for dt in [.125,.0625]:
  for tag,p in periods.items():
   ref,var=load(tag,dt)
   for K in [1,2,4]:
    d,r=decompose(ref,var,p,K=K)
    j=slice(K-1,K+2)
    print(tag,dt,K,'slopes -1,0,+1',np.round(d[j],5),'phase',np.round(r[j].imag,5),'gain',np.round(r[j].real,5))
