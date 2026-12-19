import numpy as np
d=np.memmap('/public-tools/r644/mixed_1e-05_1_.05.raw',dtype=float,mode='r',shape=(700000,125))
x,y,z=np.indices((5,5,5)).reshape(3,-1)
p=(5*x+(y+1)%5)*5+(z+x)%5
r=(5*((x+1)%5)+y)*5+z
idx=np.arange(125)
g=(2-2*np.cos(2*np.pi/5))/8
def extract(a):
 M=((a-a[:,p])**2+(a-a[:,r])**2).mean(1)/8
 h=g*(1+a)**2
 carrier=a.reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 phase=np.angle((carrier[1:]*carrier[:-1].conj()).sum(1))
 return np.stack([a.mean(1),M,h.mean(1),np.r_[0,phase.cumsum()]],axis=1)
def proj(a,t):
 b=extract(a)
 theta=b[:,3]
 c=np.hanning(len(a));c/=sum(c)
 def coef(h):return (c*(h-c@h))@np.exp(-2j*theta)
 return np.r_[t,((theta[-1]-theta[0])/(2*(len(a)-1))),c@b[:,:3],*[q for u in [coef(b[:,1]),coef(b[:,2]),coef(b[:,1]+b[:,2])] for q in [u.real,u.imag]]]
for i in range(0,len(d),2000):
 print(*proj(d[i:i+2000],i*2+2000))
