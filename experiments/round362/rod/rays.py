import numpy as np,json,math
from fractions import Fraction as Q
from math import prod
j=np.arange(-3,4)
weights=np.array([float(prod((Q(1,5)-v)/(int(n)-v)for v in range(-3,4)if int(n)!=v))for n in j])
deficit=np.array([924/1953125,14784/244140625,60984/6103515625])
def parts(p,improved):
 t=(1-5*j)[None,None,:];w=weights[None,None,:]*np.exp(1j*t*p[:,:,None])
 D=w.sum(axis=2);dD=1j*(t*w).sum(axis=2)
 z=4*np.sin(2.5*p)**2;dz=10*np.sin(5*p)
 M=abs(1-D)**2;dM=-2*((1-D).conj()*dD).real
 for n,c in enumerate(deficit,4):M+=c*z**n;dM+=n*c*dz*z**(n-1)
 G=(z+improved*(z**2/12+z**3/90))/25
 dG=dz*(1+improved*(z/6+z**2/30))/25
 return M.sum(axis=1),dM,G.sum(axis=1),dG
def run(steps):
 rows=[(st,d,k,u)for st in [0,1]for d in [1,2]for k in [.16,.08,.04,.02,.01]for u in [.0002,-.0002,.0001,-.0001]]
 st,d,k,u=np.array(rows).T
 y=np.array([np.ones(len(k)),k,np.zeros(len(k))]).T
 M,m,G,g=parts(y[:,1:],st[:,None]);vel=(m[:,0]+g[:,0])/(2*np.sqrt(M+G))
 target=2*(1+(d-1)*G/(G+M))/vel**2
 def ode(t,y):
  x=math.tan(t);Y=y[:,0];r=np.hypot(x,Y);q=-u/r
  M,m,G,g=parts(y[:,1:],st[:,None])
  A=np.exp(2*np.tanh(q));B=A**d
  v=A[:,None]*m+B[:,None]*g
  force=-2*(A*M+d*B*G)*(1-np.tanh(q)**2)*u/r**3
  return ((1+x*x)/v[:,0])[:,None]*np.stack([v[:,1],force*x,force*Y],axis=1)
 start=-math.atan(2000);h=-2*start/steps
 for i in range(steps):
  t=start+h*i
  a=ode(t,y);b=ode(t+h/2,y+a*(h/2));c=ode(t+h/2,y+b*(h/2));e=ode(t+h,y+c*h)
  y+=h*(a+2*b+2*c+e)/6
 M,m,G,g=parts(y[:,1:],st[:,None]);q=-u/np.hypot(2000,y[:,0])
 A=np.exp(2*np.tanh(q));B=A**d
 v=A[:,None]*m+B[:,None]*g
 angle=-np.arctan2(v[:,1],v[:,0])
 ratios=(angle/u).reshape(-1,4)
 val=(4*ratios[:,2:].mean(axis=1)-ratios[:,:2].mean(axis=1))/3
 return [row[:3] for row in rows[::4]],target[::4],val
r,tar,low=run(512)
r,tar,high=run(1024)
data=[]
for row,x,z,u in zip(r,tar,high,low):
 print(*row,'target and direct',x,z,'absolute difference',abs(x-z),'resolution',abs(z-u))
 data.append([*row,x,z,u])
print('max discrepancy',max(abs(high-tar)),'max grid',max(abs(high-low)))
json.dump(data,open('rays.json','w'),indent=1)
assert max(abs(high-tar))<.0001
