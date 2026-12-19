from score import *
from scipy.special import roots_hermitenorm
t=np.arange(481)/8
def free(K,W,moving,corr,n):
 x,w=roots_hermitenorm(n);w=w/np.sqrt(2*np.pi)
 V=v*moving;G=g if moving else 1.;m=mass(K);q=x/W;k0=G*V*m/B
 def sig(k,U,P):
  om=np.hypot(np.sqrt(B)*k,m)
  f=(U+1j*P/om)/2;b=U-f
  return np.exp(-1j*np.outer(t,om-V*k))@(w*f)+np.exp(1j*np.outer(t,om+V*k))@(w*b)
 P=-1j*G*(m+V*q)
 if corr==1:P+=-1j*B/(2*m*G)*q**2
 if corr!=2:return sig(k0+G*q,1.,P)
 h=-q*q;hp=-2*q+x*x*q
 a=B/(2*m);b=V/B
 H=b*hp+h/(2*m)
 J=-1j*m*b*hp+.5j*h-1j*V*(b*h+q*H)
 Hm=-h/(2*m)
 Jm=-.5j*h-1j*V*q*Hm
 return sig(k0+G*q,1+a*H,P+G*a*J)+sig(-k0+G*q,a*Hm,G*a*Jm)
def panel(K,W,n):
 out=[]
 for key,(i,k) in codes.items():
  d=free(K,W,0,i,n);s=free(K,W,1,k,n)
  out.append(dict(K=K,W=W,case=key,**stats(d,s,t)))
 return out
if __name__=='__main__':
 rows=[]
 for K in [1,2]:
  for W in [8,12,18,24,48,96,192,384,768,1536]:
   a=panel(K,W,128);b=panel(K,W,192)
   assert max(abs(x['peak']-y['peak']) for x,y in zip(a,b))<1e-5
   rows+=b
 save('free',rows)
