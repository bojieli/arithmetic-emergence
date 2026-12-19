import numpy as np,sys
h,T,dr=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3])
src=sys.stdin.buffer
count,tmax,width,rows=np.frombuffer(src.read(16),'i')
assert count==2 and T==tmax
r=np.arange(rows)[:,None]*dr
z=(np.arange(width)-width//2)*h
for t in range(T+1):
 for g in range(count):
  a,v=np.frombuffer(src.read(16*width*rows),'d').reshape(2,rows,width)
  assert np.all(np.isfinite(a+v))
  for R in [32,40,44]:
   res=[]
   for f in [a,a+v/.407**2]:
    x=0.
    for _ in range(5):
     dist=np.hypot(z-x,r)
     weight=np.clip((R-dist)/4,0,1)
     p=f*r*(weight*weight*(3-2*weight))
     x=np.sum(z*p)/p.sum()
    res.extend([x,p.sum()*h*dr*2*np.pi,np.sqrt(np.sum(p*(r*r+(z-x)**2))/p.sum())])
   assert max(abs(res[0]),abs(res[3]))<4
   print(t,g,R,*res,np.average(z.ravel(),weights=a[0]))
assert not src.read(1)
