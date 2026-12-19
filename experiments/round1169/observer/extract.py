import numpy as np,sys
path,k,h=sys.argv[1:];k=int(k);h=float(h)
d=round(240/h)
a=np.memmap(path,dtype='f8',mode='r')[-8001*(2*d+1)*10:].reshape(8001,2*d+1,10)
u=a[:,:,k]+1j*a[:,:,k+1]
r=np.arange(-d,d+1)*h
offset=np.arange(-36,37)*h
x=r[:,None]-offset
w=.5+.5*np.cos(np.pi*np.clip(abs(x)-120,0,40)/40)
w[abs(x)>=160]=0
I=abs(u)**2
s=I@w
assert s.min()>0
e=(I@(x*w))/s
np.savez_compressed(sys.stdout.buffer,e=e)
