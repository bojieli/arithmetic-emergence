from study import *
u=T[q];v=np.roll(u,-1,axis=0)
m=(u*v/(u+v)).mean(0);a=(u/(u+v)).mean(0);t=1/(1/(u+v)).mean(0)
assert max(np.ptp(x) for x in [m,a,t])<1e-12
D=np.array([[Harm+A,Harm-A],[Harm-A,Harm+A]])/2
X=m[0];s=a[0];k=t[0]
E=np.array([[X+k*s*s,X-k*s*(1-s)],[X-k*s*(1-s),X+k*(1-s)**2]])
B=np.array([D,D,E,E[::-1,::-1]])
low=np.linalg.inv(np.linalg.inv(B).mean(0));high=B.mean(0)
print('same, mixed, lower, upper',D,E,low,high)
x=np.array([1,1])/np.sqrt(2)
y=x*[1,-1]
slow=np.sqrt(x@high@x);fastdir=np.sqrt(y@low@y)
print('max slow, min fast, min gap',slow,fastdir,(fastdir-slow)/np.sqrt((fastdir**2+slow**2)/2))
print('mixed +,+ lag 1',np.sqrt(x@np.array([[1,0],[0,-1]])@E@np.array([[1,0],[0,-1]])@x))
print('aligned target',target,'limit compatibility',target**2-Harm)
