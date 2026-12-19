"""Only normalized source-site echoes enter these decisions."""
from math import exp,log,log2,fsum
import json
K=.20890894205034952
k=K/64;J=1+K-k
r=1+.04*(.2*log(84.79318771573914)-.8)
a=.64*((1+1/r)/2)**2*(1+r*r)/2
times=(1,2,4,8,16,64,256)
weights={t:[(2 if j else 1)*exp(-a*j*j/(4*t)) for j in range(225)] for t in times}
def choice(arr,tol):
 if any(x is None for x in arr):return None
 d=round(arr[0])
 if d>0 and max(abs(x-d) for x in arr)<=tol:return d
def infer(u,early=False):
 assert len(u)==(161 if early else 897) and abs(u[0]-1)<1e-10
 mean=(1-u[1])*r/.04
 second=(u[2]-u[1]+.04*(1+r**-2)*mean)*r/.04**2
 variance=second-mean**2
 degree=18*(k*k+J*J)/variance
 c=[1]+[(u[4*i]+u[4*i-1])/2 for i in range(1,41 if early else 225)]
 y={t:fsum(v*f for v,f in zip(c,w))/fsum(w[:len(c)]) for t,w in weights.items() if not early or t<=8}
 def h(x,y):return log2(x/y) if min(x,y)>0 else None
 slopes=[h(y[t],y[4*t]) for t in ((1,2) if early else (1,2,4,16,64))]
 dec=choice(slopes[:2],.45)
 err=1e-7
 low=[h(y[t]-err,y[4*t]+err) for t in (1,2)]
 high=[h(y[t]+err,y[4*t]-err) for t in (1,2)]
 stable=dec is not None and choice(low+high,.45)==dec
 return dict(mean=mean,degree=degree,nominal=choice([degree],.25),R=list(y.values()),slopes=slopes,decision=dec,stable=stable)
if __name__=="__main__":print(json.dumps([infer(list(map(float,s.split()))) for s in open('records.txt')],indent=1))
