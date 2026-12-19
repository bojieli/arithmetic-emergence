"""Integrate energy and momentum of the actual numerical tilted data independently."""
from pathlib import Path
import tempfile,subprocess
import numpy as np
from scipy.special import roots_legendre
table=Path('../../round1115/cauchy')
m=np.sqrt((1-np.cos(2*np.pi/5))/4)
A=.009208151015845567
W=70
E0=np.pi**1.5*W**3*A*A*((2*m*m+1.5/W**2)/4+A*A*(1-np.cos(4*np.pi/5))/(256*2**1.5))
def calc(v,n,step,exe):
    x,w=roots_legendre(n)
    y,u=roots_legendre(n//2)
    gamma=1/np.sqrt(1-v*v)
    R,U=np.meshgrid(300*(1+x),y,indexing='ij')
    weight=(300*2*np.pi/gamma*np.outer(w,u)*R**2).ravel()
    r=R.ravel()*np.sqrt(1-U.ravel()**2)
    z=R.ravel()*U.ravel()/gamma
    def call(r,z):
        raw=np.column_stack((abs(r),z,np.full_like(z,v)))
        result=subprocess.check_output([exe,table/'rest.bin'],input=raw.tobytes())
        return np.frombuffer(result,dtype='d').reshape(-1,2,5)
    def derivative(f):
        return (8*(f(step)-f(-step))-(f(2*step)-f(-2*step)))/(12*step)
    dz=derivative(lambda d:call(r,z+d)[:,0])
    dr=derivative(lambda d:call(r+d,z)[:,0])
    x,p=call(r,z).transpose(1,0,2)
    F=x*(2+x)
    E=np.dot(weight,np.mean(.5*(dr*dr+dz*dz+p*p)+(F-np.roll(F,-1,axis=1))**2/64,axis=1))
    P=np.dot(weight,np.mean(-p*dz,axis=1))
    print(v,n,step,'E,P,P/E, relative error E,P (ppm)',E,P,P/E,(E/E0/gamma-1)*1e6,(P/E0/gamma/v-1)*1e6)
    assert abs(P/E0/gamma/v-1)<1e-7 and abs(E/E0/gamma-1)<1e-7
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'audit'
    subprocess.run(['c++','-std=c++17','-O3',table/'audit.cpp','-o',exe],check=True)
    for v in [.2,.3]:
        for n,h in [(180,.05),(320,.025)]:calc(v,n,h,exe)
