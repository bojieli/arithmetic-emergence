import numpy as np
N=.47915742374995507
t=np.array([2/3,14/15]);w=np.array([7/32,25/32])
for k in range(4):assert abs(w@t**k-7/(7+k))<1e-14
s=np.sqrt(t)
print(576*s,15*N*w/s,-14*N)
u=np.linspace(-1,1,100001)
F=lambda x:np.maximum(0,1-x*x)**6
D=lambda x:-12*x*np.maximum(0,1-x*x)**5
for fun,exact,order in [(F,N*(1-15*u*u)*F(u),0),(D,N*((1-15*u*u)*D(u)-30*u*F(u)),1)]:
 pred=N*(-14*fun(u)+sum(15*b/r**order*fun(u/r) for b,r in zip(w,s)))
 err=np.linalg.norm(pred-exact)/np.linalg.norm(exact)
 print(order,err)
 assert err<.007
