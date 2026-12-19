from score import *
from scipy.special import roots_hermitenorm
B=.95;m=np.sqrt((2-2*np.cos(2*np.pi/5))/8);v=np.sqrt(B/5)
def free(W,moving,t,n,one=False):
 x,w=roots_hermitenorm(n)
 gamma=g if moving else 1
 V=v if moving else 0
 d=x*gamma/W;k=gamma*m*V/B+d
 om=np.hypot(m,np.sqrt(B)*k)
 f=.5*(1+(gamma*m+V*d)/om)
 w=w/np.sqrt(2*np.pi)
 q=np.exp(-1j*np.outer(t,om-V*k))@(w*f)
 if not one:q+=np.exp(1j*np.outer(t,om+V*k))@(w*(1-f))
 return -np.unwrap(np.angle(q))
def calc(W,n,one=False,step=.25):
 t=np.arange(0,60+step/2,step);tau=t/g
 p,q=[free(W,b,t,n,one) for b in [0,1]]
 a=PchipInterpolator(p,t)(q);idx=np.where(tau[None,:]-tau[:,None]>=20)
 i,j=idx
 w=1e6*((a[j]-a[i])/(tau[j]-tau[i])-1)
 k=np.argmax(abs(w))
 return dict(W=W,n=n,one=int(one),step=step,phase=max(abs(q-free(W,0,tau,n,one))),whole=(a[-1]/tau[-1]-1)*1e6,worst=w[k],start=t[i[k]],end=t[j[k]],rms=np.sqrt(np.mean(w*w)))
if __name__=='__main__':
 z=[]
 for W in [8,12,18,24,36,48,72,96]:
  for one in [False,True]:
   d=calc(W,192,one)
   e=calc(W,128,one)
   assert abs(d['worst']-e['worst'])<1e-6,(d,e)
   z.append(d)
 for step in [.125,.0625]:z.append(calc(12,192,False,step))
 save('free',z)
