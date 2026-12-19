import numpy as np
from fractions import Fraction as F
from math import comb
from numpy.polynomial import Polynomial as P
coeff=[73920,13860,-9240,-2464,2016,264,-231]
d=[1,-4,6,-9,11,-14,16]
Q=[55520,192512,658688,962560,1093120,4587520,7827456,98304,-2703360,21626880,43253760,30277632,7569408]
def T(n,x):
 t,u=1,x
 for _ in range(abs(n)):t,u=u,2*x*u-t
 return t
# Check identity at 17 points since both sides have degree at most 16.
for j in range(17):
 x=F(j-8,8)
 assert (1-x)**4*sum(a*x**i for i,a in enumerate(Q))==sum(a*(1-T(n,x)) for a,n in zip(coeff,d))
for left in [-1,0]:
 # Recover degree-12 Bernstein coefficients by replacing x with left + z/(1+z)
 b=[F(sum(a*comb(12-i,k-h)*comb(i,h)*left**(i-h)*(1+left)**h for i,a in enumerate(Q) for h in range(i+1) if 0<=k-h<=12-i),comb(12,k)) for k in range(13)]
 print('interval',left,left+1,min(b),max(b))
N=300
q=np.linspace(-np.pi/5,np.pi/5,2*N+1)
def M(q):return sum(a*(1-np.cos(j*q)) for a,j in zip(coeff,d))/312500
def G(q):
 v=4*np.sin(q*2.5)**2
 return v/25+v*v/300
for r in (1,2):
 U=np.fft.fft(np.eye(5))/np.sqrt(5)
 iy=2*np.pi*r*np.arange(5)/5
 Y=np.eye(5)[None]*M(q[:,None]+iy)[:,None,:]
 ratios=[];bw=[]
 for k in q:
    X=U.conj().T@np.diag(M(k+2*np.pi*np.arange(5)/5))@U
    freq=np.sqrt(np.linalg.eigvalsh(X+Y)+(G(k)+G(q))[:,None])
    if k==0:print('rest',r,freq[N])
    bw.append(freq)
 L=np.stack(bw)
 den=q[:,None]**2+q**2
 print('minimum ratio per ordered band',r,np.min((L[den!=0]-L[N,N])/den[den!=0,None],axis=0))
