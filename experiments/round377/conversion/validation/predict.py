from bands import *
from pathlib import Path
for path in sorted(Path('.').glob('0*.npy')):
 name,l,N,j,A,dt=path.stem.split('_');A=float(A);dt=float(dt);f=np.array(list(map(int,name)));l=int(l);p=2*np.pi*int(j)/int(N)
 _,g=calc(f,p,-p,0,l,4)

 modes=[band(f,p,0,1),band(f,-p,l,1),band(f,0,l,2)]
 mu=np.array([m[2][idx] for m,idx in zip(modes,[0,0,4])])
 w=np.array([m[0][idx] for m,idx in zip(modes,[0,0,4])])
 x=np.array([1,1,0],complex)
 vel=-1j*np.sin(2*np.arcsin(dt*w/2))*x/dt
 out=[]
 for i in range(round(160/dt)+1):
  if i%round(1/dt)==0:out.append(x[2])
  B=-A*A*sum(mu[:2])*(dt*i)**2/5
  acc=-(w*w+B*(2+B)*mu)*x
  acc[2]-=2*w[2]*g*np.exp(.37j)*(1+B)*x[0]*x[1]
  vel+=dt*(.5 if i==0 else 1)*acc;x+=dt*vel
 truth,base=np.load(path)[:,1:3].T
 rms=lambda q:np.sqrt(np.mean(abs(q[80:])**2))/160
 rec=np.load(path)
 err=max(abs(rec[:,4]-B*(rec[:,0]/160)**2))/abs(B)
 factor=rms(truth-base)/rms(truth-out)
 print(path.stem,abs(g),rms(truth-base),rms(truth-out),factor,err,abs(g)>.001,err<.02 and (abs(g)<=.001 or factor>20))
