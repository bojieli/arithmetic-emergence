exec(open('run.py').read().split('q=subprocess')[0])
exec('def mode'+open('run.py').read().split('def mode')[1].split('R=np.array')[0])
import tempfile
weights=np.array([60.,60.])
t=np.arange(721)
def b(z):
 q=(z-np.array([[300.],[420.]]))/weights[:,None]+.5
 v=np.clip(q,0,1)
 return -.0031655*v**3*(10+v*(-15+6*v))
def A(z):
 q=(z-np.array([[300.],[420.]]))/weights[:,None]+.5
 v=np.clip(q,0,1)
 return -.0031655*weights[:,None]*(v**4*(2.5+v*(-3+v))+np.maximum(q-1,0))
def dr(z):
 B=(A(z+r)-A(z-r))/(2*np.where(r==0,1,r));B[:,0]=b(z)[:,0]
 return np.stack([B,b(z+r)+b(z-r)-2*B])
with tempfile.TemporaryFile() as f:
 f.write(b''.join(pre))
 for z in np.arange(round(T/dt)+1)*dt:dr(z).tofile(f)
 f.seek(0)
 q=subprocess.check_output(['./planar',str(L),str(h),str(dt),str(T),'4'],stdin=f)
Z=np.frombuffer(q,'d').reshape(T+1,10,125)
R=np.array([[age(Z[:,k],Z[:,2+4*k+j]) for j in range(4)] for k in range(2)])
np.savez(f'pulse{h}.npz',R=R)
x=(R[1]-R[0]).reshape(2,2,-1)
for i,z in enumerate(x[:,0]-x[:,1]):
 g=z*1e6
 print('h, mode, width',h,i,60,'late rates',*[round(float(np.polyfit(t[j:],g[j:],1)[0]),4) for j in [540,600]],'min,max,final',round(g.min(),2),round(g.max(),2),round(g[-1],2))
