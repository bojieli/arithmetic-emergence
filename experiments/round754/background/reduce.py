import numpy as np,sys
src=sys.stdin.buffer
h=float(sys.argv[1])
nr,nz,T,step,taps=np.frombuffer(src.read(20),dtype='i')
z=(np.arange(taps)-taps//2)*h*step
for t in range(T+1):
 x=np.frombuffer(src.read(8*125*taps),dtype='d').reshape(25,5,taps)
 a=np.einsum('ijk,j->ik',x,np.exp(4j*np.pi*np.arange(5)/5))/5
 p=(abs(a)**2).sum(axis=0)
 delta=x.mean(axis=(0,1))-.0003*z
 print(t,p.max(),np.sqrt(p.mean()),abs(delta[abs(z)<150]).max(),p[abs(z)<150].max())
