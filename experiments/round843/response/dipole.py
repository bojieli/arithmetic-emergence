exec(open('run.py').read().split('q=subprocess')[0])
import tempfile
def x(tag):
 a=np.loadtxt(f'../../round791/uniform/uniform_{tag}200_.04_720_2.txt')
 return a[(a[:,1]==0)&(a[:,2]==36)]
g=x('w')[:,9]*c
obs=np.array([x(q+'w')[:,3]-x(j)[:,3] for q,j in [('w','l'),('m','m')]])
t=np.arange(T+1)
A=CubicSpline(np.arange(-1000,1721),np.pad(g,1000,mode='edge')).antiderivative(2)
I=A.antiderivative()
def dr(z):
 rr=r[1:]
 q=3*(A(z+rr)+A(z-rr)-(I(z+rr)-I(z-rr))/rr)/(2*rr**2)
 b=np.r_[A(z,2),q]
 return np.stack([b,b*(abs(z-200/c)<90)])
n=2
R=36/c
nb=int(R/h)+6
with tempfile.TemporaryFile() as f:
 f.write(b''.join(pre))
 for z in np.arange(round(T/dt)+1)*dt:dr(z).tofile(f)
 f.seek(0)
 q=subprocess.check_output(['./dipole',str(L),str(h),str(dt),str(T),str(n),str(nb)],stdin=f)
Z=np.frombuffer(q,'complex128').reshape(T+1,2+2*n,nb,25)
r=r[:nb]
def centroid(a,u):
 P=CubicSpline(r,np.sum(abs(a)**2,axis=-1),axis=1)
 D=CubicSpline(r,2*r*r*np.sum((a.conj()*u).real,axis=-1),axis=1)
 return c*D.integrate(0,R)/(P.integrate(0,R)-R*P(R))
out=np.array([[centroid(Z[:,k],Z[:,2+n*k+j]) for k in range(2)] for j in range(n)])
point=-c*A(t)
np.savez(f'dipole{h}.npz',out=out,obs=obs,point=point)
for end in [380,660,720]:
 print('step',h,'t',end,'W M M-W, RMS err W M M-W')
 for label,y in zip(['data','point','wave','gate'],[obs,np.tile(point,(2,1)),*out]):
  y=np.vstack([y,y[1]-y[0]])
  e=y-np.vstack([obs,obs[1]-obs[0]])
  print(label,*np.round(y[:,end],7),*np.round(np.mean(e[:,:end+1]**2,axis=1)**.5,7))
