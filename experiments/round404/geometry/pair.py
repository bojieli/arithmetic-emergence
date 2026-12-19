import numpy as np,sys
exec(open('check.py').read().split('for amp in')[0])
# Angular velocity b, radial velocity v. Integrate the polar equations directly.
def polar(q,p):
 R=np.sqrt(avg(q*q));n=q/R;v=avg(p*n)
 return R,n,v,(p-v*n)/R
def ref(N,dt):
 h=100/N
 execsrc=open('live.py').read().split('rng=')[1].split('def idx1')[0]
 loc={'u':np.arange(N)[:,None]*h}
 exec('rng='+execsrc,globals(),loc)
 S=polar(loc['X'],loc['p'])
 k=2*np.pi*np.fft.fftfreq(N,h)[:,None]
 def dr(q,d):return np.fft.ifft((1j*k)**d*np.fft.fft(q,axis=0),axis=0).real
 def rhs(R,n,v,b):
  g=n*m0(n*n)/2;V=avg(n*g)/4
  dn=dr(n,1);K=6*avg(dn**2)-avg(b*b)
  f=6*dr(n,2)+2*(6*dr(R,1)*dn-v*b)/R-R**2*g
  return v,b,6*dr(R,2)-R*K-4*R**3*V,f-n*(avg(n*f)+avg(b*b))
 def add(S,f,t):return tuple(x+t*y for x,y in zip(S,f))
 for i in range(round(4/dt)):
  a=rhs(*S);b=rhs(*add(S,a,dt/2));c=rhs(*add(S,b,dt/2));d=rhs(*add(S,c,dt))
  S=tuple(x+dt/6*(y+2*z+2*w+r) for x,y,z,w,r in zip(S,a,b,c,d))
 R,n,v,b=S
 print('norm constraint',N,dt,abs(avg(n*n)-1).max(),flush=True)
 np.save('ref%d'%N,R*n)
if __name__=='__main__':
 if sys.argv[1]=='ref':ref(int(sys.argv[2]),float(sys.argv[3]))
 else:
  A=np.load('ref128.npy')
  print('refinement',norm(A[::2]-np.load('ref64.npy')))
  for dt in [.025,.0125,.00625]:
   for h in [1.,.5,.25,.125,.0625]:
    def get(step):
     q=np.load('x%s_%s.npy'%(h,step))
     off=(np.array([1,2,-1])@cell[:3])%5
     f=np.fft.fft(q,axis=0)/len(q);k=np.fft.fftfreq(len(q),1/len(q))
     return (np.exp(2j*np.pi*np.arange(128)[:,None]*k/128)@(f*np.exp(-2j*np.pi*k[:,None]*off*h/100))).real
    q=get(dt);qp=get(dt/2);z=(4*qp-q)/3
    print(h,dt,norm(q-A),norm(qp-A),norm(z-A),norm(z-A)/norm(A-1))
