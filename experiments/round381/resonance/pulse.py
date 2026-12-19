from bands import *
import subprocess as sp
sp.run(['g++','-O3','-march=native','pulse.cpp','-o','pulse'],check=True)
N=640
w=np.arange(N)-N//2
z=np.arange(5)
def measure(D,r):
    mu,g,V=calc(r,0)
    X=np.einsum('ij,taizw,z->tajw',V,D,np.exp(-2j*np.pi*r*z/5)/5)
    Q,P=np.fft.fft(X,axis=-1).transpose(1,0,2,3)
    k=np.fft.fftfreq(N)*2*np.pi
    h=2-2*np.cos(5*k)
    v=h/25+h*h/300+(1-np.cos(k[:,None]*J)@W)/4
    return (abs(P)**2+abs(Q)**2*(mu[:,None]+v)).sum(axis=-1)
for a,step in [(.003,10),(.0015,20)]:
 for k in [0,np.pi/20,np.pi/10]:
    out=[]
    for r in [1,2]:
        freq,*_=par(r,k)
        V=calc(r,k)[2];u=V[:,0]*np.sign(V[0,0])
        X=a*u[:,None,None]*np.exp(2j*np.pi*r*z[:,None]/5+1j*k*w-w*w/(4*16**2))
        ini=np.stack([2*X.real,2*freq*X.imag])
        Y=np.frombuffer(sp.run(['./pulse',str(step)],input=ini.tobytes(),stdout=sp.PIPE,check=True).stdout,dtype='d').reshape(-1,2,5,5,N)
        target=measure(Y,2*r)[1:].mean(axis=0)
        out.append(target/measure(Y,r)[0].sum())
    print('a dt k ratio band4 species2',a,1/step,k,out[1].sum()/out[0].sum(),out[1][3]/out[1].sum(),out,flush=True)
