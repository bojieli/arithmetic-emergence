import sys,numpy as np
a=np.memmap(sys.argv[1],dtype='f8',mode='r')
k=int(sys.argv[2]);v=float(sys.argv[3]);h=float(sys.argv[4]);d=round(240/h)
x=a[-8001*(2*d+1)*10:].reshape(8001,2*d+1,10)
u=x[:,:,k]+1j*x[:,:,k+1]
t=np.arange(8001);o=np.floor(v*t/h+.5)*h
m=np.sqrt((2-2*np.cos((2 if k==0 else 4)*np.pi/5))/8)
base=np.arange(-d,d+1)*h
s=np.angle(u[0,d+1]*u[0,d-1].conj())/(2*h);vel=s/np.hypot(s,m)
p=np.zeros(8001)
for i in range(2,8000):
 e=0.
 if i>=480:
  w=i-480
  y=base+o[w]-p[w];use=abs(y)<160
  assert abs(o[w]-p[w])<80 and max(abs(base[use]+o[w]-p[i]))<480
  f=abs(u[w,use])**2*(.5+.5*np.cos(np.pi/40*np.clip(abs(y[use])-120,0.,40.)))
  e=f@y[use]/f.sum()
 vel=np.clip(vel+.007/120**2*e,-.65,.65)
 p[i+1]=p[i]+np.clip(vel+.15/120*e,-.65,.65)
np.savez_compressed(sys.stdout.buffer,q=u[:,d-36:d+37],p=p)
